# Báo cáo có doc lỗi cột (rà ngày 2026-11-30)

Tiêu chí: doc có câu "Không có cột khai báo tĩnh", hoặc mục 7 có từ 3 ô `[?]` trở lên. Tất cả đều là nháp Ollama chưa duyệt, nên chạy lại sẽ ghi đè (bản cũ được sao lưu ở `_plan/ollama_backup/`).

## Nhóm A: in chứng từ, nay đã trích được cột từ file mẫu/QWeb (xếp hàng Ollama viết lại) (73)

| # | Ưu tiên | Loại | report_id | Tên | Lý do | Số cột mẫu | Mẫu |
|---|---|---|---|---|---|---|---|
| 1 | 1 | print | `cc1_account_report:action_print_export_customer_invoice` | Xuất/Nhập hóa đơn khách hàng | no_cols, tpl_has_cols | 42 | ods |
| 2 | 1 | print | `cc1_account_report:action_print_export_journal_entries` | Xuất/Nhập bút toán | no_cols, tpl_has_cols | 48 | ods |
| 3 | 1 | print | `cc1_account_report:action_print_export_journal_items` | Xuất/Nhập hạng mục bút toán | no_cols, tpl_has_cols | 24 | ods |
| 4 | 1 | print | `cc1_account_report:action_print_export_vendor_bill` | Xuất/Nhập hóa đơn nhà cung cấp | no_cols, tpl_has_cols | 44 | ods |
| 5 | 1 | print | `cc1_account_report:action_print_phieu_ke_toan_tong_hop` | Phiếu kế toán tổng hợp | no_cols, tpl_has_cols | 8 | ods |
| 6 | 1 | print | `cc1_approval_report:advance_request_report` | BM.01TT - Báo cáo đề nghị tạm ứng | no_cols | - | qweb |
| 7 | 1 | print | `cc1_frm:report_chung_tu_hach_toan` | Chứng từ hạch toán | no_cols, tpl_has_cols | 6 | ods |
| 8 | 1 | print | `cc1_frm:report_chung_tu_hach_toan_cn` | Chứng từ hạch toán công nợ | no_cols, tpl_has_cols | 6 | ods |
| 9 | 1 | print | `cc1_frm:report_chung_tu_ke_toan_pdf` | Chứng từ kế toán_mẫu mới (PDF) | no_cols, tpl_has_cols | 5 | ods |
| 10 | 1 | print | `cc1_frm:report_chung_tu_ke_toan_xlsx` | Chứng từ kế toán_mẫu mới (XLSX) | no_cols, tpl_has_cols | 5 | ods |
| 11 | 1 | print | `cc1_frm:report_phieu_chi_pdf` | Phiếu Chi | no_cols, tpl_has_cols | 8 | ods |
| 12 | 1 | print | `cc1_frm:report_phieu_nhap_mua_pdf` | Phiếu Nhập Mua (PDF) | no_cols, tpl_has_cols | 8 | ods |
| 13 | 1 | print | `cc1_frm:report_phieu_nhap_mua_xlsx` | Phiếu Nhập Mua (XLSX) | no_cols, tpl_has_cols | 8 | ods |
| 14 | 1 | print | `cc1_frm:report_phieu_thu_pdf` | Phiếu Thu | no_cols, tpl_has_cols | 8 | ods |
| 15 | 1 | print | `l10n_vn_xb_stock_reports:act_report_c200_s11dn` | Bảng kê Xuất-Nhập-Tồn | sec7_q121 | - | qweb |
| 16 | 1 | print | `xb_account_business_offset:action_report_account_business_offset` | Bù trừ công nợ | sec7_q16 | - | qweb |
| 17 | 1 | print | `xb_account_loan_reports:re_loan_note_bidv_disbursement_action_report` | Giấy Đề Nghị Giải Ngân (BIDV) | no_cols, tpl_has_cols | 5 | ods |
| 18 | 1 | print | `xb_account_reports:action_print_journal_entries` | Bút toán | no_cols, tpl_has_cols | 44 | ods |
| 19 | 1 | print | `xb_sign:action_sign_request_print_logs` | Nhật ký hoạt động | sec7_q43 | - | qweb |
| 20 | 2 | print | `cc1_ipc_report:construction_value_sheet_action_report` | Construction Value Sheet | no_cols, tpl_has_cols | 2 | ods |
| 21 | 2 | print | `cc1_ipc_report:construction_value_sheet_action_report_pdf` | Construction Value Sheet PDF | no_cols, tpl_has_cols | 2 | ods |
| 22 | 2 | print | `cc1_ipc_report:payment_summary_action_report` | Payment Summary | no_cols, tpl_has_cols | 14 | ods |
| 23 | 2 | print | `cc1_ipc_report:payment_summary_action_report_pdf` | Payment Summary PDF | no_cols, tpl_has_cols | 14 | ods |
| 24 | 2 | print | `cc1_pms_report:act_report_other_materials_jcs_pdf` | Other Materials JCS (TRADING - PDF) | no_cols, tpl_has_cols | 25 | ods |
| 25 | 2 | print | `cc1_pms_report:act_report_other_materials_jcs_xlsx` | Other Materials JCS (TRADING - XLSX) | no_cols, tpl_has_cols | 25 | ods |
| 26 | 2 | print | `cc1_pms_report:act_report_steel_materials_jcs_pdf` | Steel Materials JCS (TRADING - PDF) | no_cols, tpl_has_cols | 41 | ods |
| 27 | 2 | print | `cc1_pms_report:act_report_steel_materials_jcs_xlsx` | Steel Materials JCS (TRADING - XLSX) | no_cols, tpl_has_cols | 41 | ods |
| 28 | 2 | print | `cc1_project_audit:action_print_business_trip_request` | Business Trip Request | no_cols, tpl_has_cols | 4 | odt |
| 29 | 2 | print | `ipc_interim_payment_certificates_odoo:action_report_construction_ipc` | Báo cáo IPC | sec7_q28 | - | qweb |
| 30 | 2 | print | `job_order_subcontracting_extend:report_action_subcontractor_joborder` | Subcontracting Job Order | sec7_q5 | - | qweb |
| 31 | 2 | print | `odoo_job_costing_management:job_costing_report` | Job Costing | sec7_q237 | - | qweb |
| 32 | 2 | print | `odoo_job_costing_management:project_report` | Project Report | sec7_q23 | - | qweb |
| 33 | 2 | print | `odoo_job_costing_management:task_report` | Task Report | sec7_q140 | - | qweb |
| 34 | 2 | print | `xb_project_audit:project_audit_action_report` | Kiểm toán dự án | no_cols, tpl_has_cols | 11 | odt |
| 35 | 2 | print | `xb_project_audit:project_audit_ncr_action_report` | Báo cáo NCR | no_cols, tpl_has_cols | 1 | ods |
| 36 | 2 | print | `xb_project_audit:project_audit_ncr_xlsx_action_report` | Xuất Excel NCR | no_cols, tpl_has_cols | 1 | ods |
| 37 | 2 | print | `xb_project_daily_log:report_project_daily_log` | Nhật ký thi công | no_cols, tpl_has_cols | 26 | ods |
| 38 | 2 | print | `xb_subcontractor_contract_advance_payment_request:f4_ipc_construction_report_action_report_pdf` | F4 - Payment & Advance Summary (PDF) | sec7_q58 | - | qweb |
| 39 | 2 | print | `xb_subcontractor_contract_advance_payment_request:f4_ipc_construction_report_action_report_xlsx` | F4 - Payment & Advance Summary (XLSX) | no_cols, tpl_has_cols | 67 | ods |
| 40 | 3 | print | `cc1_purchase_report:act_report_purchase_order_pdf` | Purchase Order (.pdf) | no_cols, tpl_has_cols | 10 | ods |
| 41 | 3 | print | `cc1_purchase_report:act_report_purchase_order_xlsx` | Purchase Order (.xlsx) | no_cols, tpl_has_cols | 10 | ods |
| 42 | 3 | print | `cc1_purchase_report:act_report_request_for_quotation_pdf` | Request for Quotation (.pdf) | no_cols, tpl_has_cols | 13 | ods |
| 43 | 3 | print | `cc1_requisition_report:bang_danh_gia_va_chap_thuan_chon_ncc_action_report` | Bảng đánh giá & chấp thuận chọn NCC | no_cols, tpl_has_cols | 20 | ods |
| 44 | 3 | print | `cc1_requisition_report:material_purchase_order_action_report` | Material Purchase Order | no_cols, tpl_has_cols | 4 | ods |
| 45 | 3 | print | `cc1_requisition_report:report_purchase_requisition_pdf` | Purchase Requisition PDF | no_cols, tpl_has_cols | 11 | ods |
| 46 | 3 | print | `xb_purchase_amendment:action_report_purchase_amendment` | Purchase addendum | sec7_q56 | - | qweb |
| 47 | 4 | print | `cc1_sale_report:act_report_bao_gia_vat_tu_thep_trading_pdf` | [CC1-KDVT-01-BM06] Steel Material Quotation (Trading - PDF) | no_cols, tpl_has_cols | 11 | ods |
| 48 | 4 | print | `cc1_sale_report:act_report_cc1_bao_gia_vat_tu_thep` | [CC1-KDVT-01-BM06] Steel Material Quotation | no_cols, tpl_has_cols | 1 | ods |
| 49 | 4 | print | `cc1_sale_report:act_report_cc1_bao_gia_vat_tu_thep_va_khac_trading` | [CC1-KDVT-01-BM06] Others And Steel Material Quotation (Trading) | no_cols, tpl_has_cols | 1 | ods |
| 50 | 4 | print | `cc1_sale_report:act_report_cc1_bao_gia_vat_tu_thep_va_khac_trading_pdf` | [CC1-KDVT-01-BM06] Others And Steel Material Quotation (Trading - PDF) | no_cols, tpl_has_cols | 1 | ods |
| 51 | 4 | print | `cc1_sale_report:report_cc1_sale_quotation` | [CC1-KDVT-01-BM08] Other Material Quotation | no_cols, tpl_has_cols | 1 | ods |
| 52 | 4 | print | `xb_sale_amendment:action_report_sale_amendment` | Contract Amendment | sec7_q56 | - | qweb |
| 53 | 5 | print | `cc1_hcm:action_print_ds_hd_hien_hanh` | DS hợp đồng hiện hành | no_cols, tpl_has_cols | 19 | ods |
| 54 | 5 | print | `cc1_hcm_recruitment:action_print_phieu_ung_tuyen_noi_bo` | Phiếu ứng tuyển nội bộ | no_cols, tpl_has_cols | 11 | odt |
| 55 | 5 | print | `cc1_hcm_recruitment:action_print_thong_tin_ung_vien` | Thông tin ứng viên | no_cols, tpl_has_cols | 49 | ods |
| 56 | 5 | print | `cc1_hcm_recruitment_survey:action_report_recruiment_assess_applicant` | PHIẾU ĐÁNH GIÁ PHỎNG VẤN | no_cols, tpl_has_cols | 1 | odt |
| 57 | 5 | print | `cc1_hr_overtime:action_print_overtime_cost_sheet` | In bảng tính chi phí làm thêm giờ | sec7_q12 | 16 | ods |
| 58 | 5 | print | `cc1_pa:action_report_print_pa_progress_report` | Báo cáo tiến độ đánh giá PA | no_cols, tpl_has_cols | 25 | ods |
| 59 | 5 | print | `cc1_pa:action_report_print_pa_result_summary` | Bảng tổng hợp kết quả PA | no_cols, tpl_has_cols | 48 | ods |
| 60 | 5 | print | `xb_hr_contest:contest_result_report` | In kết quả cuộc thi | sec7_q10 | - | qweb |
| 61 | 5 | print | `xb_hr_payroll:action_contribution_register` | Chi tiết phiếu lương theo Đăng ký đóng góp | no_cols | - | qweb |
| 62 | 5 | print | `xb_hr_payroll:action_report_payslip` | Phiếu lương | sec7_q20 | - | qweb |
| 63 | 5 | print | `xb_hr_payroll:payslip_details_report` | Chi tiết phiếu lương | sec7_q32 | - | qweb |
| 64 | 6 | print | `cc1_stock_report:act_report_bien_ban_giao_nhan_khac_pdf` | [CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ KHÁC - PDF | sec7_q36 | 9 | ods |
| 65 | 6 | print | `cc1_stock_report:act_report_bien_ban_giao_nhan_khac_xlsx` | [CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ KHÁC - XLSX | sec7_q36 | 9 | ods |
| 66 | 6 | print | `cc1_stock_report:act_report_bien_ban_giao_nhan_thep_pdf` | [CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ THÉP - PDF | sec7_q36 | 9 | ods |
| 67 | 6 | print | `cc1_stock_report:act_report_bien_ban_giao_nhan_thep_xlsx` | [CC1-KDVT] BIÊN BẢN GIAO NHẬN VẬT TƯ THÉP - XLSX | sec7_q36 | 9 | ods |
| 68 | 6 | print | `cc1_stock_report:act_report_phieu_xuat_kho_pdf` | Phiếu Xuất Kho (PDF) | sec7_q32 | 8 | ods |
| 69 | 6 | print | `cc1_stock_report:act_report_phieu_xuat_kho_xlsx` | Phiếu Xuất Kho (XLSX) | sec7_q32 | 8 | ods |
| 70 | 6 | print | `cc1_stock_report:action_print_cc1_picking_qweb` | CC1-KDVT-01-BM20_BIEN BAN GIAO NHAN HANG HOA | sec7_q12 | - | qweb |
| 71 | 9 | print | `cc1_document:action_report_office_documentary_list` | Báo cáo danh sách công văn | sec7_q28 | - | qweb |
| 72 | 9 | print | `xb_attachment_zip_download:action_request_print_attachment` | Báo cáo danh sách tài liệu đính kèm | sec7_q24 | 6 | ods |
| 73 | 9 | print | `xb_business_trip_approval:business_trip_request_report` | In Phiếu Đề Xuất Công Tác | sec7_q40 | - | qweb |

## Nhóm B: in chứng từ, bộ trích vẫn chưa ra cột (chạy lại không sửa được; cần Claude viết theo chế độ complete) (62)

| # | Ưu tiên | Loại | report_id | Tên | Lý do | Số cột mẫu | Mẫu |
|---|---|---|---|---|---|---|---|
| 1 | 1 | print | `asset_mro_maintenance_management:asset_mro_maintenance_equipment_report` | Print Maintenance Request | no_cols | - | qweb |
| 2 | 1 | print | `l10n_vn_xb:account_move_action_payment_receipt` | Phiếu Thu/Chi (Mẫu 01-TT/02-TT) | no_cols | - | qweb |
| 3 | 1 | print | `l10n_vn_xb:act_report_account_move_journal_entry` | Phiếu kế toán | no_cols | - | qweb |
| 4 | 1 | print | `l10n_vn_xb:act_report_account_payment` | Phiếu Thu/Chi (Mẫu 01-TT/02-TT) | no_cols | - | qweb |
| 5 | 1 | print | `l10n_vn_xb:report_accounting_circular_external_preview_action` | Xem trước Mẫu Báo cáo Thông tư Kế toán Việt Nam Tiêu chuẩn | no_cols | - | qweb |
| 6 | 1 | print | `l10n_vn_xb:report_accounting_external_preview_action` | Xem trước Mẫu Báo cáo Kế toán Việt Nam Tiêu chuẩn | no_cols | - | qweb |
| 7 | 1 | print | `l10n_vn_xb_account_asset:account_asset_card` | Thẻ tài sản cố định (S23-DN) | no_cols | - | qweb |
| 8 | 1 | print | `odoo_customer_progress_billing:customer_progress_billing_custom` | Progress Billing | no_cols | - | qweb |
| 9 | 1 | print | `xb_account_reports:action_print_unc_agribank_a4_template_pdf` | UNC - Agribank (A4) | no_cols | - | none |
| 10 | 1 | print | `xb_account_reports:action_print_unc_bidv_a5_template_pdf` | UNC - BIDV (A5) | no_cols | - | none |
| 11 | 1 | print | `xb_account_reports:action_print_unc_bv_bank_a5_template_pdf` | UNC - BVBank (A5) | no_cols | - | none |
| 12 | 1 | print | `xb_account_reports:action_print_unc_dungchung_a5_template_pdf` | UNC chung (BIDV, SHB, VCB, VTB) (A5) | no_cols | - | none |
| 13 | 1 | print | `xb_account_reports:action_print_unc_ivb_a4_template_pdf` | UNC - Indovina (A4) | no_cols | - | none |
| 14 | 1 | print | `xb_account_reports:action_print_unc_mb_bank_a5_template_pdf` | UNC - MB Bank (A5) | no_cols | - | none |
| 15 | 1 | print | `xb_account_reports:action_print_unc_mbv_a5_template_pdf` | UNC - MBV (A5) | no_cols | - | none |
| 16 | 1 | print | `xb_account_reports:action_print_unc_nam_a_bank_a4_template_pdf` | UNC - Nam A Bank (A4) | no_cols | - | none |
| 17 | 1 | print | `xb_account_reports:action_print_unc_ncb_a5_template_pdf` | UNC - NCB (A5) | no_cols | - | none |
| 18 | 1 | print | `xb_account_reports:action_print_unc_ocb_a5_template_pdf` | UNC - OCB (A5) | no_cols | - | none |
| 19 | 1 | print | `xb_account_reports:action_print_unc_pg_bank_a5_template_pdf` | UNC - PGBank (A5) | no_cols | - | none |
| 20 | 1 | print | `xb_account_reports:action_print_unc_sacombank_a4_template_pdf` | UNC - Sacombank (A4) | no_cols | - | none |
| 21 | 1 | print | `xb_account_reports:action_print_unc_shb_a5_template_pdf` | UNC - SHB (A5) | no_cols | - | none |
| 22 | 1 | print | `xb_account_reports:action_print_unc_techcombank_a5_template_pdf` | UNC - Techcombank (A5) | no_cols | - | none |
| 23 | 1 | print | `xb_account_reports:action_print_unc_tpbank_a5_template_pdf` | UNC - TPBank (A5) | no_cols | - | none |
| 24 | 1 | print | `xb_account_reports:action_print_unc_vcb_a5_template_pdf` | UNC - Vietcombank (A5) | no_cols | - | none |
| 25 | 1 | print | `xb_account_reports:action_print_unc_vib_a4_template_pdf` | UNC - VIB (A4) | no_cols | - | none |
| 26 | 1 | print | `xb_account_reports:action_print_unc_vietinbank_a5_template_pdf` | UNC - Vietinbank (A5) | no_cols | - | none |
| 27 | 1 | print | `xb_account_reports:action_print_unc_vp_bank_a5_template_pdf` | UNC - VPBank (A5) | no_cols | - | none |
| 28 | 1 | print | `xb_account_reports_custom:action_print_counterpart_ledger` | Bảng kê chứng từ theo tài khoản đối ứng | no_cols | - | qweb |
| 29 | 1 | print | `xb_approval_document_report:action_report_xb_approval_summary` | Tóm tắt phê duyệt | no_cols | - | qweb |
| 30 | 1 | print | `xb_sign:sign_report_green_savings_action` | Tiết kiệm sinh thái bằng cách sử dụng chữ ký điện tử | no_cols | - | qweb |
| 31 | 2 | print | `construction_contracting_change_order:construction_contract_change_report` | Print Change Order | no_cols | - | qweb |
| 32 | 2 | print | `hotfix_project_audit_report:project_audit_car_action_report` | Báo cáo CAR | no_cols | - | ods |
| 33 | 2 | print | `hotfix_project_audit_report:project_audit_car_xlsx_action_report` | Xuất Excel CAR | no_cols | - | ods |
| 34 | 2 | print | `job_costing_work_package:report_work_package` | Work Package | no_cols | - | qweb |
| 35 | 2 | print | `odoo_job_costing_management:print_note_report` | Notes | no_cols | - | qweb |
| 36 | 2 | print | `xb_project_audit:project_audit_car_action_report` | Báo cáo CAR | no_cols | - | ods |
| 37 | 2 | print | `xb_project_audit:project_audit_car_xlsx_action_report` | Xuất Excel CAR | no_cols | - | ods |
| 38 | 3 | print | `material_purchase_requisitions:report_purchase_requisition` | Purchase Requisition | no_cols | - | qweb |
| 39 | 4 | print | `sale_blanket_order:report_blanket_order` | Blanket Order | no_cols | - | qweb |
| 40 | 5 | print | `cc1_approval_report:payment_advance_request_report` | BM.03TT - Báo cáo thanh toán tạm ứng | no_cols | - | qweb |
| 41 | 5 | print | `cc1_approval_report:payment_request_report` | BM.02TT - Báo cáo đề nghị thanh toán | no_cols | - | qweb |
| 42 | 5 | print | `cc1_approval_report:sheet_advance_request_report` | BM.01TT - Báo cáo đề nghị tạm ứng | no_cols | - | qweb |
| 43 | 5 | print | `cc1_hcm_payslip_report:action_report_print_final_payslip_settlement` | Quyết toán thôi việc | no_cols | - | ods |
| 44 | 5 | print | `cc1_hcm_payslip_report:action_report_template_payslip_report` | Phiếu lương | no_cols | - | ods |
| 45 | 5 | print | `cc1_hcm_recruitment:action_print_bang_mo_ta_cong_viec` | Bảng mô tả công việc | no_cols | - | odt |
| 46 | 5 | print | `cc1_hcm_recruitment:action_print_cc1_danh_muc_ho_so_nhan_viec` | Danh mục hồ sơ nhận việc | no_cols | - | ods |
| 47 | 5 | print | `cc1_hcm_recruitment:action_print_cc1_thay_doi_tinh_trang_nhan_su` | Phiếu thay đổi tình trạng nhân sự | no_cols | - | odt |
| 48 | 5 | print | `cc1_hcm_recruitment:action_print_cc1_thu_moi_nhan_viec` | Thư mời nhận việc | no_cols | - | odt |
| 49 | 5 | print | `cc1_hcm_recruitment:action_print_phieu_duyet_luong` | Phiếu duyệt lương | no_cols | - | odt |
| 50 | 5 | print | `cc1_hcm_recruitment:action_print_yeu_cau_tuyen_dung` | Yêu cầu tuyển dụng | no_cols | - | ods |
| 51 | 5 | print | `cc1_hcm_recruitment:action_report_form_applicant_info_qr_code` | Mẫu mã QR cho Thông tin Ứng viên | no_cols | - | qweb |
| 52 | 5 | print | `cc1_hr_reclassify:action_print_14_form_qdtv_theo_don_nghi_viec_template` | 14. FORM_QĐTV_THEO ĐƠN NGHỈ VIỆC | no_cols | - | odt |
| 53 | 5 | print | `xb_attendance_device_qrcode:action_report_attendance_device_qr_code` | Mã QR thiết bị chấm công | no_cols | - | qweb |
| 54 | 5 | print | `xb_hr_maintenance:action_report_maintenance_equipment_qr_code` | QR Code | no_cols | - | qweb |
| 55 | 5 | print | `xb_hr_payroll:payslip_batch_report` | Bảng lương (PDF) | no_cols | - | qweb |
| 56 | 9 | print | `cc1_document:action_report_document_location_qr_code` | Báo cáo in mã QR vị trí lưu trữ | no_cols | - | qweb |
| 57 | 9 | print | `cc1_document:action_report_document_transfer_qr_code` | Bảng in mã QR tài liệu cứng | no_cols | - | qweb |
| 58 | 9 | print | `cc1_document:action_report_document_workspace_qr_code` | Bảng in mã QR thư mục | no_cols | - | qweb |
| 59 | 9 | print | `job_staffing_plan_manpower:staffing_plan_report_custom` | Định biên nhân sự | no_cols | - | qweb |
| 60 | 9 | print | `print_meeting_minutes:report_meeting_minutes` | Print Meeting Minutes | no_cols | - | qweb |
| 61 | 9 | print | `xb_document_base:action_report_document_document_qr_code` | Mã QR báo cáo tài liệu | no_cols | - | qweb |
| 62 | 9 | print | `xb_planning:report_planning_slot` | Lập kế hoạch | no_cols | - | qweb |

## Nhóm C: báo cáo khác, mục 7 có từ 3 ô [?] trở lên (xếp hàng Ollama viết lại, có sửa hỏi lại từng cột) (90)

| # | Ưu tiên | Loại | report_id | Tên | Lý do | Số cột mẫu | Mẫu |
|---|---|---|---|---|---|---|---|
| 1 | 1 | account_report_custom | `l10n_vn_cc1_account_reports:ccdc_monthly_allocation_report` | Bảng phân bổ CCDC theo tháng | sec7_q32 | - | - |
| 2 | 1 | account_report_custom | `l10n_vn_cc1_account_reports:ccdc_yearly_allocation_report` | Bảng phân bổ CCDC theo năm | sec7_q9 | - | - |
| 3 | 1 | account_report_custom | `l10n_vn_cc1_account_reports:invoice_payment_detail_report` | Bảng kê chi tiết thu tiền của hóa đơn | sec7_q25 | - | - |
| 4 | 1 | account_report_custom | `l10n_vn_cc1_account_reports:invoice_payment_fx_difference_report` | Bảng kê chi tiết thu tiền theo hóa đơn có chênh lệch tỷ giá | sec7_q6 | - | - |
| 5 | 1 | account_report_custom | `l10n_vn_cc1_account_reports:overdue_debt_tracking_report` | Báo cáo theo dõi nợ quá hạn (S10-DN) | sec7_q34 | - | - |
| 6 | 1 | account_report_custom | `l10n_vn_cc1_account_reports:s07dn_cc1_report` | Sổ quỹ của tài khoản 1111 | sec7_q38 | - | - |
| 7 | 1 | account_report_custom | `l10n_vn_cc1_account_reports:s38dn_cc1_report` | Sổ Chi Tiết Tài Khoản (S38-DN) - CC1 | sec7_q3 | - | - |
| 8 | 1 | account_report_custom | `l10n_vn_xb_account_reports_tt200:bang_tinh_phan_bo_khau_hao_tai_san_co_dinh_report` | Bảng tính phân bổ khấu hao tài sản cố định | sec7_q10 | - | - |
| 9 | 1 | account_report_custom | `l10n_vn_xb_account_reports_tt200:ccdc_allocation_report` | Bảng phân bổ CCDC/ PB chi phí trả trước | sec7_q13 | - | - |
| 10 | 1 | account_report_custom | `l10n_vn_xb_account_reports_tt200:s02adn_report` | Chứng từ ghi sổ (S02a-DN) | sec7_q6 | - | - |
| 11 | 1 | account_report_custom | `l10n_vn_xb_account_reports_tt200:s02bdn_report` | Sổ Đăng ký Chứng từ ghi sổ (S02b-DN) | sec7_q16 | - | - |
| 12 | 1 | account_report_custom | `l10n_vn_xb_account_reports_tt200:s02c1dn_report` | Sổ Cái (dùng cho hình thức Chứng từ ghi sổ) (S02c1-DN) | sec7_q24 | - | - |
| 13 | 1 | account_report_custom | `l10n_vn_xb_account_reports_tt200:s03a1dn_report` | Sổ Nhật ký thu tiền (S03a1-DN) | sec7_q8 | - | - |
| 14 | 1 | account_report_custom | `l10n_vn_xb_account_reports_tt200:s03a2dn_report` | Sổ Nhật ký chi tiền (S03a2-DN) | sec7_q19 | - | - |
| 15 | 1 | account_report_custom | `l10n_vn_xb_account_reports_tt200:s03a3dn_report` | Sổ nhật ký mua hàng (S03a3-DN) | no_cols | - | - |
| 16 | 1 | account_report_custom | `l10n_vn_xb_account_reports_tt200:s03a4dn_report` | Sổ Nhật ký bán hàng (S03a4-DN) | sec7_q3 | - | - |
| 17 | 1 | account_report_custom | `l10n_vn_xb_account_reports_tt200:s05dn_report` | Sổ Cái (dùng cho hình thức Nhật ký - Chứng từ) (S05-DN) | sec7_q36 | - | - |
| 18 | 1 | account_report_custom | `l10n_vn_xb_account_reports_tt200:s07adn_report` | Sổ kế toán chi tiết quỹ tiền mặt (S07a-DN) | sec7_q21 | - | - |
| 19 | 1 | account_report_custom | `l10n_vn_xb_account_reports_tt200:s21dn_report` | Sổ tài sản cố định (S21-DN) | sec7_q13 | - | - |
| 20 | 1 | account_report_custom | `l10n_vn_xb_account_reports_tt200:s23dn_report` | Thẻ Tài sản cố định (S23-DN) | no_cols | - | - |
| 21 | 1 | account_report_custom | `l10n_vn_xb_account_reports_tt200:s32dn_report` | Sổ chi tiết thanh toán với người mua/người bán bằng ngoại tệ (S32-DN) | sec7_q31 | - | - |
| 22 | 1 | account_report_custom | `l10n_vn_xb_account_reports_tt200:s33dn_report` | Sổ theo dõi thanh toán bằng ngoại tệ (S33-DN) | sec7_q4 | - | - |
| 23 | 1 | account_report_custom | `l10n_vn_xb_account_reports_tt200:s34dn_report` | Sổ chi tiết tiền vay (S34-DN) | sec7_q9 | - | - |
| 24 | 1 | account_report_custom | `l10n_vn_xb_account_reports_tt200:s51dn_report` | Sổ theo dõi chi tiết nguồn vốn kinh doanh (S51-DN) | sec7_q21 | - | - |
| 25 | 1 | account_report_custom | `l10n_vn_xb_account_reports_tt200:s63dn_report` | Sổ chi tiết thuế GTGT được miễn giảm (S63-DN) | sec7_q17 | - | - |
| 26 | 1 | account_report_custom | `xb_account_reports:aged_payable_report` | Tuổi nợ phải trả | sec7_q7 | - | - |
| 27 | 1 | account_report_custom | `xb_account_reports:aged_receivable_report` | Tuổi nợ phải thu | sec7_q6 | - | - |
| 28 | 1 | account_report_custom | `xb_account_reports:general_ledger_report` | Sổ cái | sec7_q4 | - | - |
| 29 | 1 | account_report_custom | `xb_account_reports:partner_ledger_report` | Sổ cái đối tác | sec7_q14 | - | - |
| 30 | 1 | account_report_custom | `xb_account_reports_custom:account_counterpart_statement_report` | Bảng kê chứng từ theo tài khoản đối ứng | no_cols | - | - |
| 31 | 1 | account_report_custom | `xb_account_reports_custom:analytic_plan_balance_report` | Bảng cân đối phát sinh theo vụ việc | sec7_q23 | - | - |
| 32 | 1 | account_report_custom | `xb_account_reports_custom:contract_detail_report_cc1` | Sổ chi tiết hợp đồng (S35-DN) - CC1 | sec7_q9 | - | - |
| 33 | 1 | account_report_custom | `xb_account_reports_custom:customer_account_detail_ledger_report` | Sổ chi tiết công nợ của 1 khách hàng | sec7_q6 | - | - |
| 34 | 1 | account_report_custom | `xb_account_reports_custom:partner_debt_balance_report` | Bảng tổng hợp công nợ nhiều tài khoản | sec7_q17 | - | - |
| 35 | 1 | account_report_custom | `xb_account_reports_custom:project_balance_report` | Bảng cân đối phát sinh công nợ công trình | sec7_q22 | - | - |
| 36 | 1 | account_report_custom | `xb_account_reports_custom:statement_contract_report` | Bảng kê chứng từ theo hợp đồng | sec7_q16 | - | - |
| 37 | 1 | account_report_custom | `xb_account_reports_custom:statement_report` | Bảng kê chứng từ | sec7_q8 | - | - |
| 38 | 1 | account_report_formula | `l10n_vn_cc1_account_reports:balance_sheet_c200_report_cc1` | Bảng cân đối kế toán | sec7_q6 | - | - |
| 39 | 1 | account_report_formula | `l10n_vn_cc1_account_reports:profit_and_loss_cc1_report` | Báo cáo kết quả hoạt động kinh doanh | sec7_q10 | - | - |
| 40 | 1 | client_js | `xb_account_overview:frm_action_overview` | Overview | no_cols | - | - |
| 41 | 1 | client_js | `xb_account_reports_overview:frm_action_reports_overview` | Tổng quan báo cáo | no_cols | - | - |
| 42 | 1 | sql_view | `xb_account:move.line.views` | Dòng bút toán đối ứng | sec7_q5 | - | - |
| 43 | 1 | sql_view | `xb_account_asset:asset.asset.report` | Phân tích tài sản | sec7_q5 | - | - |
| 44 | 1 | sql_view | `xb_account_budget:budget.report` | Budget Report | sec7_q29 | - | - |
| 45 | 1 | sql_view | `xb_report:report.template.union` | Report Template Union | sec7_q12 | - | - |
| 46 | 1 | wizard | `l10n_vn_xb_account_reports:l10n_vn.c119.01gtgt` | Bảng kê hóa đơn, chứng từ bán ra (01 -1/GTGT) | sec7_q17 | - | - |
| 47 | 1 | wizard | `l10n_vn_xb_account_reports:l10n_vn.c119.02gtgt` | Bảng kê hóa đơn, chứng từ mua vào (01 - 2/GTGT) | sec7_q35 | - | - |
| 48 | 1 | wizard | `l10n_vn_xb_account_reports:l10n_vn.s03adn` | Sổ nhật ký chung (S03a-DN) | sec7_q20 | - | - |
| 49 | 1 | wizard | `l10n_vn_xb_account_reports:l10n_vn.s07dn` | Sổ quỹ tiền mặt (S07-DN) | sec7_q20 | - | - |
| 50 | 1 | wizard | `l10n_vn_xb_account_reports:l10n_vn.s08dn` | Sổ tiền gửi ngân hàng (S08-DN) | sec7_q3 | - | - |
| 51 | 1 | wizard | `l10n_vn_xb_account_reports_tt200:l10n_vn.s03a3dn` | Sổ nhật ký mua hàng (S03a3-DN) | no_cols | - | - |
| 52 | 1 | wizard | `l10n_vn_xb_account_reports_tt200:l10n_vn.s23dn.fixed.asset.card` | Thẻ Tài sản cố định (S23-DN) | no_cols | - | - |
| 53 | 1 | wizard | `l10n_vn_xb_account_reports_tt89:l10n_vn.c119.gtgt.tt89` | Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026) | no_cols | - | - |
| 54 | 1 | wizard | `l10n_vn_xb_account_reports_tt89:l10n_vn.c119.gtgt.tt89.sale` | Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026) | no_cols | - | - |
| 55 | 1 | wizard | `l10n_vn_xb_stock_reports:wizard.l10n_vn.c200_s10dn` | Sổ chi tiết vật liệu, dụng cụ (S10-DN) | sec7_q53 | - | - |
| 56 | 1 | wizard | `l10n_vn_xb_stock_reports:wizard.l10n_vn.c200_s11dn` | Bảng kê Xuất-Nhập-Tồn (S11-DN) | no_cols | - | - |
| 57 | 1 | wizard | `l10n_vn_xb_stock_reports:wizard.l10n_vn.c200_s12dn` | Thẻ Kho (S12-DN) | sec7_q57 | - | - |
| 58 | 1 | wizard | `l10n_vn_xb_stock_reports:wizard.l10n_vn.stock_inout` | Bảng kê nhập kho hàng hóa | sec7_q86 | - | - |
| 59 | 1 | wizard | `xb_account_reports_custom:account.partner.ledger.wizard` | Sổ chi tiết công nợ của 1 khách hàng | sec7_q6 | - | - |
| 60 | 1 | wizard | `xb_account_reports_custom:balance.detail.report.wizard` | Bảng cân đối phát sinh công nợ | no_cols | - | - |
| 61 | 2 | account_report_custom | `xb_account_partner_ledger_by_project_report:partner_ledger_by_business_plan_report` | Sổ cái đối tác theo dự án | sec7_q5 | - | - |
| 62 | 2 | client_js | `deliverable_payment_plan:action_output_dashboard` | Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Chủ Đầu Tư | no_cols | - | - |
| 63 | 2 | client_js | `deliverable_payment_plan:action_output_dashboard_subcontract` | Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Nhà Thầu | no_cols | - | - |
| 64 | 2 | sql_view | `auditlog:auditlog.log.line.view` | Auditlog - Chi tiết nhật ký (trường đã cập nhật) | sec7_q71 | - | - |
| 65 | 2 | sql_view | `xb_project_issue:project.issue.report` | Thống kê vấn đề dự án | sec7_q17 | - | - |
| 66 | 2 | web_page | `deliverable_payment_plan_portal:route.my.production_progress_report` | Production Progress Dashboard (/my/production_progress_report) | no_cols | - | - |
| 67 | 3 | sql_view | `xb_purchase_requisition_request:purchase.order.requisition.union` | Purchase Order & Blanket Order Union | sec7_q36 | - | - |
| 68 | 3 | sql_view | `xb_purchase_stock:purchase.bill.price.diff.report` | Chênh lệch giá ĐMH và hóa đơn NCC | sec7_q3 | - | - |
| 69 | 4 | sql_view | `xb_sale_subscription:sale.subscription.report` | Phân tích MRR thuê bao | sec7_q55 | - | - |
| 70 | 4 | sql_view | `xb_sale_subscription:subscr.mrr.churn.retention.report` | Phân tích MRR tỷ lệ giữ chân/rời bỏ | sec7_q28 | - | - |
| 71 | 5 | sql_view | `xb_hr_appraisal:hr.appraisal.report` | Thống kê đánh giá | sec7_q28 | - | - |
| 72 | 5 | sql_view | `xb_hr_appraisal_skills:hr.appraisal.skill.report` | Báo cáo kỹ năng đánh giá | sec7_q22 | - | - |
| 73 | 5 | sql_view | `xb_hr_expense_advance_opening:employee.advance.union` | Employee Advance Journal Items Union | sec7_q25 | - | - |
| 74 | 5 | sql_view | `xb_hr_holidays:hr.leave.detail` | Chi tiết nghỉ | sec7_q26 | - | - |
| 75 | 5 | sql_view | `xb_hr_overtime:hr.employee.overtime` | Tăng ca Nhân viên | sec7_q9 | - | - |
| 76 | 5 | sql_view | `xb_hr_payroll:hr.payroll.analysis` | Phân tích Lương | sec7_q7 | - | - |
| 77 | 5 | sql_view | `xb_hr_payroll:hr.payroll.contribution.analysis` | Phân tích Đóng góp từ Lương | sec7_q12 | - | - |
| 78 | 5 | sql_view | `xb_hr_payroll:payslip.personal.income.tax.analysis` | Phân tích Thuế thu nhập cá nhân | sec7_q24 | - | - |
| 79 | 5 | sql_view | `xb_hr_seniority:hr.employee.seniority` | Thâm niên nhân viên | sec7_q22 | - | - |
| 80 | 5 | web_page | `xb_hr_appraisal_survey:route.appraisal.results` | Appraisal Survey Results (/appraisal/<int:appraisal_id>/results) | no_cols | - | - |
| 81 | 5 | wizard | `cc1_hcm_payslip_report:hr.payroll.report` | In bảng lương nhân viên | no_cols | - | - |
| 82 | 5 | wizard | `cc1_pa:hr.appraisal.report.wizard` | Báo cáo tiến độ đánh giá PA | no_cols | - | - |
| 83 | 5 | wizard | `xb_hr_payroll:payslip.lines.contribution.register` | Chi tiết phiếu lương theo Đăng ký đóng góp | no_cols | - | - |
| 84 | 6 | wizard | `cc1_stock_report:stock.receipt.register.wizard` | Bảng kê phiếu nhập | no_cols | - | - |
| 85 | 9 | client_js | `xb_approval_document:action_xb_approval_personal_dashboard` | Bảng điều khiển của tôi | no_cols | - | - |
| 86 | 9 | sql_view | `xb_appointment:appointment.report` | Báo cáo phân tích cuộc hẹn | sec7_q16 | - | - |
| 87 | 9 | sql_view | `xb_approval_request_union:approval.request.union` | Tất cả đề nghị tạm ứng/thanh toán | sec7_q7 | - | - |
| 88 | 9 | sql_view | `xb_helpdesk:report.helpdesk.sla` | Báo cáo SLA | sec7_q21 | - | - |
| 89 | 9 | sql_view | `xb_helpdesk:report.helpdesk.ticket` | Báo cáo Yêu cầu hỗ trợ | sec7_q43 | - | - |
| 90 | 9 | sql_view | `xb_planning:planning.analysis.report` | Báo cáo phân tích phân ca | sec7_q5 | - | - |
