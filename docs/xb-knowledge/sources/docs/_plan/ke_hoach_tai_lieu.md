# Kế hoạch viết tài liệu nghiệp vụ theo danh sách module

Cập nhật: 2026-11-07. Nguồn: `module_list.xlsx` (977 module đã cài, phiên bản 17.0).

Written for: người phụ trách tài liệu và BA theo dõi tiến độ.

## Phạm vi

- Tổng 977 module đã cài. Đưa vào kế hoạch **653 module tùy chỉnh** (tác giả Xboss, XB, Viindoo, các biến thể tên).
- **Không đưa vào** 296 module Odoo S.A. gốc và các module bên thứ ba (Probuse, Softhealer, Cybrosys...). Lý do: tài liệu này mô tả nghiệp vụ của Xboss; module gốc Odoo đã có tài liệu chuẩn. Nếu cần, bổ sung sau.
- Phân nhóm theo **tên kỹ thuật** (từ khóa), chưa đối chiếu với `category` trong manifest. Bước đầu tiên của mỗi nhóm là BA xác nhận lại phân loại.

## Thứ tự ưu tiên

| Thứ tự | Nhóm | Số module | Số cụm (batch) |
|---|---|---|---|
| 1 | Kế toán & Tài chính | 168 | 54 |
| 2 | Mua hàng | 18 | 6 |
| 3 | Bán hàng | 20 | 8 |
| 4 | IPC & Dự án thi công | 24 | 12 |
| 5 | Tồn kho & Sản xuất | 41 | 17 |
| 6 | Nhân sự & Lương | 115 | 25 |
| 7 | Hệ thống & Tiện ích | 166 | 64 |
| 8 | Khác / Cần phân loại (cc1_* PMS, khách sạn, khác) | 101 | 83 |

Nhóm 1–6 là nghiệp vụ lõi, làm theo thứ tự yêu cầu: kế toán, mua hàng, bán hàng, IPC, tồn kho, nhân sự. Nhóm 7–8 làm sau khi nhóm lõi xong.

## Quy trình cho mỗi cụm

1. Đọc model, view, menu, báo cáo, security của các module trong cụm theo quy trình của skill `xb-module-docs`.
2. Viết model lớn thành file riêng trong `docs/models/`; model phụ gom vào chứng từ cha.
3. Cập nhật `docs/_registry/modules.md`, `modules.json`, `provenance.json`, `glossary.md`, `README.md`.
4. Kiểm tra theo mục 7 của skill. Đánh dấu cụm là `done` trong bảng dưới và trong `batch_plan.json`.

Đánh dấu theo `_registry/modules.json` (cập nhật 2026-11-07):
- `[x]`: mọi module hạng A của cụm đã có tài liệu (`documented` hoặc `documented_in_parent`).
- `[~]`: cụm còn ít nhất một module hạng A ở trạng thái `partial`.
- `[-]`: cụm không có module hạng A (chỉ có hạng B, C, X). Module hạng B được gom vào tài liệu cha sau, không tính vào dấu này.

⚠ = module có bản mới trên hệ thống (cần đối chiếu phiên bản trước khi viết).

### Tình trạng hạng A theo nhóm (registry, 2026-11-07)

| Nhóm | Đã viết | Partial | Ghi chú |
|---|---|---|---|
| 1. Kế toán & Tài chính | 18 | 0 | |
| 2. Mua hàng | 1 | 0 | |
| 3. Bán hàng | 0 | 0 | |
| 4. IPC & Dự án thi công | 4 | 0 | |
| 5. Tồn kho & Sản xuất | 2 | 0 | |
| 6. Nhân sự & Lương | 16 + 3 gom vào cha | 0 | |

Toàn registry (cập nhật 2026-11-07): hạng A: 74 module, đều đã có tài liệu (71 `documented`, 3 `documented_in_parent`). Hạng B: 315 module đã gom vào tài liệu cha hoặc tài liệu model nền (`documented_in_parent`, trong đó có 91 tài liệu `nen_*`), 39 module chưa có model đích (`pending_parent`: mixin, module không có source hoặc không có model rõ ràng). Ngoài kế hoạch (87 module): đề xuất 7 hạng A đã viết, 37 hạng B và 43 hạng C, chờ BA xác nhận phân loại.

## Kế toán & Tài chính

- [x] **B001** — `account_spread_cost_revenue` (đã viết: bảng phân bổ, menu, phân quyền, báo cáo)
- [-] **B002** — `base_account_merge` (bậc B, không có chứng từ cha: ghi provenance, chờ tài liệu danh mục tài khoản)
- [-] **B003** — `cc1_account_accountant`, `cc1_account_action`, `cc1_account_report`, `cc1_account_tax_report`
- [-] **B004** — `cc1_approval_report`
- [-] **B005** — `cc1_hcm_contract_sign`, `cc1_hcm_payslip_account`, `cc1_hcm_payslip_account_report`, `cc1_hcm_payslip_report`, `cc1_hcm_payslip_report_mysign`
- [-] **B006** — `cc1_hr_contract_report`, `cc1_hr_expense`
- [-] **B007** — `cc1_parent_account`
- [x] **B008** — `cc1_pms_report`
- [-] **B009** — `cc1_purchase_report`, `cc1_purchase_stock_account`
- [-] **B010** — `cc1_report`
- [-] **B011** — `cc1_requisition_report`
- [-] **B012** — `cc1_sale_report`
- [-] **B013** — `cc1_stock_report`
- [-] **B014** — `fleet_report_fuel`, `fleet_report_inspection`, `fleet_report_insurance`, `fleet_report_maintenance`
- [-] **B015** — `hotfix_account_patch`
- [-] **B016** — `hotfix_approval_support_mapping_payment`
- [-] **B017** — `hotfix_cc1_hcm_payslip_account_report_8`
- [-] **B018** — `hotfix_l10n_vn_cc1_account_reports_2`, `hotfix_l10n_vn_cc1_account_reports_3`, `hotfix_l10n_vn_xb_account_reports_11`, `hotfix_l10n_vn_xb_accounting_sinvoice_10`, `hotfix_l10n_vn_xb_accounting_sinvoice_13`, `hotfix_l10n_vn_xb_accounting_sinvoice_16`, `hotfix_l10n_vn_xb_accounting_sinvoice_9`
- [-] **B019** — `hotfix_my_sign`
- [-] **B020** — `hotfix_project_audit_report`
- [-] **B021** — `hotfix_stock_account_cogs_1`
- [-] **B022** — `hotfix_xb_account`, `hotfix_xb_account_aggregated_tax_3`, `hotfix_xb_account_approval_loan`, `hotfix_xb_account_budget`, `hotfix_xb_account_reconciliation_1`, `hotfix_xb_account_reconciliation_2`, `hotfix_xb_account_reports_10`, `hotfix_xb_sign_extend`
- [-] **B023** — `hotfix_xb_stock_picking_invoice_01`
- [x] **B024** — `l10n_vn_cc1_account_reports`, `l10n_vn_xb`, `l10n_vn_xb_account_asset`, ⚠ `l10n_vn_xb_account_reports`, `l10n_vn_xb_account_reports_tt200`, `l10n_vn_xb_account_reports_tt89`, ⚠ `l10n_vn_xb_accounting_sinvoice`, ⚠ `l10n_vn_xb_edi`
- [x] **B025** — `l10n_vn_xb_edi_pos`, `l10n_vn_xb_einvoice_sync_base`, `l10n_vn_xb_hr_account`, `l10n_vn_xb_hr_payroll`, `l10n_vn_xb_hr_payroll_account`, `l10n_vn_xb_hr_payroll_account_overtime`, `l10n_vn_xb_hr_payroll_administrative_region`, `l10n_vn_xb_loan_management`
- [-] **B026** — `l10n_vn_xb_pos`, `l10n_vn_xb_sinvoice_sync`, `l10n_vn_xb_stock_reports`, `l10n_vn_xb_vat_counterpart`, `l10n_vn_xb_vat_tags`
- [x] **B027** — `xb_account`, `xb_account_accountant`, ⚠ `xb_account_adjust`, `xb_account_aggregated_tax`, `xb_account_analytic`, `xb_account_analytic_distribution_export`, `xb_account_analytic_enforce`, `xb_account_approval_invoice_auto_fetch`
- [x] **B028** — `xb_account_approval_loan`, `xb_account_asset`, `xb_account_asset_depreciation_milestone`, `xb_account_asset_mpr`, `xb_account_asset_purchase`, `xb_account_asset_tool`, `xb_account_auto_transfer`, `xb_account_bank_statement_import`
- [x] **B029** — `xb_account_bank_statement_import_rje`, `xb_account_base`, `xb_account_budget`, `xb_account_business_offset`, `xb_account_counterpart`, `xb_account_counterpart_account_update_tax_tags`, `xb_account_debit_note`, `xb_account_description`
- [x] **B030** — `xb_account_expense_tax_nosync`, `xb_account_loan_reports`, `xb_account_lock_date`, `xb_account_overview`, `xb_account_partner_ledger_by_project_report`, `xb_account_payment`, `xb_account_payment_loan`, `xb_account_reconciliation`
- [-] **B031** — `xb_account_reconciliation_extract`, `xb_account_report_account_analytic`, `xb_account_report_filter_account`, `xb_account_reports`, `xb_account_reports_custom`, `xb_account_reports_export_ods`, `xb_account_reports_filter_apply`, `xb_account_reports_overview`
- [-] **B032** — `xb_account_spread_cost_revenue`, `xb_account_unique_ref`
- [-] **B033** — `xb_approval_document_report`
- [-] **B034** — `xb_auto_pos_order_invoice`
- [x] **B035** — `xb_bank_statememnt_integration`
- [x] **B036** — `xb_hr_account`, `xb_hr_contract_mysign`, `xb_hr_contract_reports`, `xb_hr_contract_sign`, `xb_hr_employee_resign`, ⚠ `xb_hr_expense`, `xb_hr_expense_advance_opening`, `xb_hr_expense_analytic`
- [x] **B037** — `xb_hr_expense_approval`, ⚠ `xb_hr_expense_compute_price`, `xb_hr_expense_employee_advance`, `xb_hr_expense_employee_advance_request`, `xb_hr_expense_payment_widget`, `xb_hr_payroll_account`, `xb_hr_payroll_account_entry_analytic`, `xb_hr_payroll_account_request`
- [-] **B038** — `xb_hr_reclassify_report`, `xb_hr_stock_account`
- [-] **B039** — `xb_inter_company_invoice`
- [-] **B040** — `xb_ir_action_report_sequence`
- [-] **B041** — `xb_legal_invoice_number`
- [x] **B042** — `xb_loan_extend`, `xb_loan_management` (xb_loan_management đã viết bản demo; còn xb_loan_extend)
- [-] **B043** — `xb_mysign`, `xb_mysign_hcm`
- [-] **B044** — `xb_partner_account`
- [-] **B045** — `xb_product_standard_price_access_account`
- [-] **B046** — `xb_project_task_assign`
- [-] **B047** — `xb_refund_account`
- [x] **B048** — `xb_report`, ⚠ `xb_report_direct_print`, `xb_report_fillpdf`, `xb_report_fonts`, `xb_report_office`, `xb_report_sign`
- [-] **B049** — `xb_sale_account_request`
- [x] **B050** — `xb_sign`, `xb_sign_extend`, `xb_sign_mysign`, `xb_sign_mysign_companies`, `xb_sign_mysign_rule`, `xb_sign_rule`
- [-] **B051** — `xb_stock_account`, `xb_stock_account_moves_link`, `xb_stock_account_specific_identification`, `xb_stock_account_specific_identification_asset`, `xb_stock_account_specific_identification_landed_costs`, `xb_stock_account_specific_identification_purchase_stock`, `xb_stock_age_report`, `xb_stock_asset`
- [-] **B052** — `xb_stock_asset_equipment`, `xb_stock_picking_invoice`
- [-] **B053** — `xb_subcontractor_contract_advance_payment_request`
- [-] **B054** — `xb_workflow_dynamic_shift_accounting`

## Mua hàng

- [-] **B055** — `hotfix_xb_agreement_purchase`
- [-] **B056** — `xb_agreement_purchase`
- [-] **B057** — `xb_inter_company_sale_purchase`, `xb_inter_company_sale_purchase_contract`, `xb_inter_company_sale_purchase_stock`
- [-] **B058** — `xb_product_standard_price_access_purchase`
- [-] **B059** — `xb_purchase`, `xb_purchase_analytic`, `xb_purchase_line_numbering`, `xb_purchase_notes`, `xb_purchase_order_type`, `xb_purchase_receipt_lot`, `xb_purchase_requisition`, `xb_purchase_requisition_request`
- [x] **B060** — `xb_purchase_sale_stock_auto_create_lot`, `xb_purchase_stock`, `xb_purchase_vendor_bill_ocr`, ⚠ `xb_purchase_warning_date`

## Bán hàng

- [-] **B061** — `cc1_sales`
- [-] **B062** — `hotfix_pos_product_bom`
- [-] **B063** — `keygen_pos_receipt`
- [-] **B064** — `xb_crm`, `xb_crm_sankey`
- [-] **B065** — `xb_loyalty`, `xb_loyalty_pos`
- [-] **B066** — `xb_pos`, `xb_pos_custom_product_label`, `xb_pos_receipt_as_img`, `xb_pos_refund`
- [-] **B067** — `xb_sale`, `xb_sale_analytic`, `xb_sale_blanket_order`, `xb_sale_crm`, `xb_sale_desc_short_link`, `xb_sale_notes`, `xb_sale_qty_change_no_recompute`, `xb_sale_sankey`
- [-] **B068** — ⚠ `xb_sale_warning_date`

## IPC & Dự án thi công

- [-] **B069** — `cc1_ipc_report`
- [x] **B070** — `deliverable_payment_plan`, `deliverable_payment_plan_portal`
- [-] **B071** — `hotfix_deliverable_payment_plan_01`
- [-] **B072** — `hotfix_xb_account_ipc_7`, `hotfix_xb_job_costing_management_3`
- [-] **B073** — `ipc_interim_payment_certificates_odoo`, `ipc_interim_payment_certificates_portal`
- [-] **B074** — `max_betong_dashboard`, `max_betong_dashboard_analytic`, `max_betong_fleet`, `max_betong_product`, `max_betong_sale`
- [-] **B075** — `odoo_customer_vendor_ipc`
- [x] **B076** — `xb_account_budget_job_costing`, ⚠ `xb_account_ipc`
- [-] **B077** — `xb_concrete_executive_control_tower`, `xb_concrete_fleet`
- [x] **B078** — ⚠ `xb_job_costing_management`, `xb_job_costing_management_foreign_trade`, ⚠ `xb_job_costing_management_manufacturer`, ⚠ `xb_job_deliverable`
- [-] **B079** — `xb_mrp_betong`
- [-] **B080** — `xb_workflow_request_ipc`

## Tồn kho & Sản xuất

- [-] **B081** — `cc1_document_barcode_mobile_search`
- [-] **B082** — `fleet_maintenance_schedule`
- [-] **B083** — `fleet_service_maintenance`
- [-] **B084** — `fleet_vehicle_maintenance`
- [-] **B085** — `hotfix_stock_move_backdating_02`
- [-] **B086** — `mrp_production_dynamic_state`
- [-] **B087** — `xb_barcodes_domain_search`, `xb_barcodes_domain_search_hash_data`
- [x] **B088** — `xb_hr_maintenance`
- [-] **B089** — `xb_maintenance_approval`
- [-] **B090** — `xb_mrp_bom`, `xb_mrp_bom_secondary_uom`
- [-] **B091** — `xb_product`, `xb_product_cost_by_warehouse`, `xb_product_cost_by_warehouse_specific_identification`, `xb_product_dimensions`, `xb_product_import_override`, `xb_product_manufacturer`, `xb_product_manufacturer_secondary_uom`, `xb_product_return_reason`
- [-] **B092** — `xb_product_return_reason_stock`, `xb_product_standard_price_access`
- [-] **B093** — `xb_quality`, `xb_quality_acceptance_core`, `xb_quality_kpi_dashboard`, `xb_quality_material_acceptance`, `xb_quality_stock`, `xb_quality_work_acceptance`
- [x] **B094** — `xb_stock`, `xb_stock_analytic`, `xb_stock_costprice`, `xb_stock_equipment`, `xb_stock_import_opening`, `xb_stock_inter_transfer`, `xb_stock_landed_costs`, `xb_stock_product_cost`
- [-] **B095** — `xb_stock_transit_valuation`, `xb_stock_valuation_semi_automatic`, `xb_stock_valuation_semi_automatic_by_warehouse`
- [-] **B096** — `xb_trading_out_lot_restriction`
- [-] **B097** — `xb_website_hr_maintenance_legacy`

## Nhân sự & Lương

- [x] **B098** — `cc1_hcm`, `cc1_hcm_document`, `cc1_hcm_menu`, `cc1_hcm_payslip`, `cc1_hcm_recruitment`, `cc1_hcm_recruitment_form`, `cc1_hcm_recruitment_mass_mailing`, `cc1_hcm_recruitment_staffing_plan`
- [-] **B099** — `cc1_hcm_recruitment_survey`
- [x] **B100** — `cc1_hr_attendance_validation`, `cc1_hr_department`, `cc1_hr_holidays`, `cc1_hr_leave_accrual_plan`, `cc1_hr_leave_allocation`, `cc1_hr_manual_attendance`, `cc1_hr_manual_attendance_patch`, `cc1_hr_manual_attendance_planning`
- [-] **B101** — `cc1_hr_overtime`, `cc1_hr_payrol_attendance_planning_overtime`, `cc1_hr_payroll`, `cc1_hr_payroll_recruitment`, `cc1_hr_payroll_salary_structure`, `cc1_hr_profile`, `cc1_hr_reclassify`, `cc1_hr_recruitment_extract`
- [x] **B102** — `cc1_hr_transfer`, `cc1_hr_work_entry`, `cc1_hr_work_entry_sync_concurrent`
- [-] **B103** — `cc1_qr_attendance`
- [-] **B104** — `cc1_website_recruitment`
- [-] **B105** — `deltatech_merge_hr_job`
- [-] **B106** — `hotfix_cc1_hcm_3`, `hotfix_cc1_hcm_4`, `hotfix_cc1_hcm_5`, `hotfix_cc1_hcm_6`, `hotfix_cc1_hcm_payslip_3`, `hotfix_cc1_hr_holidays_01`
- [-] **B107** — `hotfix_xb_hr_contract_appendix`, `hotfix_xb_hr_overtime`
- [x] **B108** — `xb_attendance_device`, `xb_attendance_device_qrcode`, `xb_attendance_device_qrcode_hash_data`, `xb_attendance_device_qrcode_log`
- [-] **B109** — `xb_employee_documents`, `xb_employee_website_org_chart`
- [x] **B110** — `xb_hr_appraisal`, `xb_hr_appraisal_skills`, `xb_hr_appraisal_survey`, `xb_hr_attendance`, `xb_hr_attendance_gantt`, `xb_hr_attendance_validation`, `xb_hr_award`, `xb_hr_base`
- [x] **B111** — `xb_hr_contest`, `xb_hr_contract`, `xb_hr_contract_appendix`, `xb_hr_department`, `xb_hr_discipline`, `xb_hr_employee_advance`, `xb_hr_employee_birthday`, `xb_hr_employee_grade`
- [x] **B112** — `xb_hr_employee_relative`, `xb_hr_employee_relative_birthdate`, `xb_hr_gamification`, `xb_hr_gantt`, `xb_hr_holidays`, `xb_hr_holidays_gantt`, `xb_hr_hospital`, `xb_hr_leave_accrual_plan`
- [x] **B113** — `xb_hr_manual_attendance`, `xb_hr_manual_attendance_contract`, `xb_hr_manual_attendance_overtime`, `xb_hr_manual_attendance_planning`, `xb_hr_overtime`, `xb_hr_overtime_attendance`, `xb_hr_overtime_payroll`, `xb_hr_payroll`
- [x] **B114** — `xb_hr_payroll_administrative_region`, `xb_hr_payroll_planning`, `xb_hr_payroll_recruitment`, `xb_hr_profiles`, `xb_hr_project`, `xb_hr_public_holiday`, `xb_hr_rank`, `xb_hr_reclassify`
- [x] **B115** — `xb_hr_reclassify_contract_appendix`, `xb_hr_recruitment`, `xb_hr_recruitment_extract`, `xb_hr_recruitment_miner`, `xb_hr_recruitment_request`, `xb_hr_recruitment_sankey`, `xb_hr_recruitment_skills_resume`, `xb_hr_recruitment_survey`
- [x] **B116** — `xb_hr_role`, `xb_hr_seniority`, `xb_hr_skill_framework`, `xb_hr_skill_framework_recruitment`, `xb_hr_timesheet_payroll`, `xb_hr_training`, `xb_hr_welfare_insurance`, `xb_hr_work_entry`
- [-] **B117** — `xb_hr_work_entry_contract`, `xb_hr_work_entry_contract_attendance`, `xb_hr_work_entry_contract_attendance_holiday`, `xb_hr_work_entry_contract_attendance_planning`, `xb_hr_work_entry_contract_attendance_planning_manual_attendance`, `xb_hr_work_entry_contract_attendance_planning_overtime`, `xb_hr_work_entry_contract_manual_attendance`, `xb_hr_work_entry_contract_planning`
- [-] **B118** — `xb_hr_work_entry_holidays`
- [-] **B119** — `xb_kpi_scorecard_hr_reclassify`
- [x] **B120** — ⚠ `xb_mpr_employee_advance`
- [-] **B121** — `xb_planning_holidays`, `xb_planning_hr_skills`
- [-] **B122** — `xb_portal_hr_payslip`

## Hệ thống & Tiện ích

- [x] **B123** — `auto_database_backup`
- [-] **B124** — `bryntum_gantt_website`
- [-] **B125** — `cc1_ai`
- [-] **B126** — `cc1_appraisal_survey_base`
- [x] **B127** — ⚠ `cc1_approval`, `cc1_approval_attachment_watermark_qr_hash`
- [-] **B128** — `cc1_kpi_action_plan_importer`, `cc1_kpi_scorecard`, `cc1_kpi_scorecard_lang`
- [-] **B129** — `cc1_mail`, `cc1_mail_patch`
- [-] **B130** — `cc1_pa_kpi`, `cc1_pa_kpi_toppion`
- [-] **B131** — `cc1_project_audit`
- [-] **B132** — `cc1_vehicle_booking_approval`
- [-] **B133** — `cc1_website_contest`, `cc1_website_room`, `cc1_website_team`
- [-] **B134** — `elearning_various_doc_formats`
- [-] **B135** — `fleet_service_contract`, `fleet_service_fuel`, `fleet_service_inspection`, `fleet_service_insurance`, `fleet_service_reference`, `fleet_service_repair`
- [-] **B136** — `fleet_vehicle_contract_rental`, `fleet_vehicle_fuel`, `fleet_vehicle_inspection`, `fleet_vehicle_insurance`, `fleet_vehicle_repair`
- [-] **B137** — `fleet_vietmap_sync`
- [-] **B138** — `fleet_work_management`
- [-] **B139** — `hotfix_approval_support_change_data`, `hotfix_approval_support_change_data_2`
- [-] **B140** — `hotfix_cc1_ai`, `hotfix_cc1_frm_3`, `hotfix_cc1_kpi_scorecard_1`, `hotfix_cc1_pa_kpi`, `hotfix_cc1_pa_kpi_toppion`, `hotfix_cc1_pa_kpi_toppion_10`, `hotfix_cc1_pa_kpi_toppion_8`, `hotfix_cc1_pa_kpi_toppion_9`
- [-] **B141** — `hotfix_cc1_project_audit`, `hotfix_cc1_tender`, `hotfix_cc1_vehicle_booking_approval_01`
- [-] **B142** — `hotfix_golive_ce`
- [-] **B143** — `hotfix_jcs_uat1`
- [-] **B144** — `hotfix_sh_image_gallery`
- [-] **B145** — `hotfix_theme_cc1_3`
- [-] **B146** — `hotfix_xb_approval_45`, `hotfix_xb_approval_document`, `hotfix_xb_elearning_rating_url`, `hotfix_xb_project_audit_edit_view`, `hotfix_xb_users`, `hotfix_xb_website_cons_kpi_dashboard_04`, `hotfix_xb_website_cons_kpi_dashboard_05`, `hotfix_xb_workflow_1`
- [-] **B147** — `hotfix_xb_workflow_attachment_watermark`, `hotfix_xb_workflow_no_check_lock`
- [-] **B148** — `mail_push`
- [-] **B149** — `theme_cc1_intranet`, `theme_cc1_intranet_v2`
- [-] **B150** — `tk_advance_vehicle_repair_integrate_ks_dashboard`
- [-] **B151** — `web_dialog_searchpanel`
- [-] **B152** — `website_elearning_video`
- [-] **B153** — `xb_ai`, `xb_ai_document`, `xb_ai_integration`, `xb_ai_skills`, `xb_ai_studio`
- [-] **B154** — `xb_appointment_website`
- [x] **B155** — `xb_approval_dashboard`, `xb_approval_document`, `xb_approval_document_notify`, `xb_approval_document_qr_hash_data`, `xb_approval_project`, `xb_approval_request_union`
- [x] **B156** — `xb_approvals`, `xb_approvals_accessible_company`, `xb_approvals_configuration`
- [-] **B157** — `xb_base`, `xb_base_import`
- [-] **B158** — `xb_business_trip_approval`
- [-] **B159** — `xb_company_property`
- [x] **B160** — `xb_cons_kpi_data`
- [x] **B161** — `xb_document_base`, `xb_document_thumbnail`
- [-] **B162** — `xb_elearning`, `xb_elearning_attendee_import`, `xb_elearning_certificate_retake`, `xb_elearning_custom_certificate`, `xb_elearning_required_slide`, `xb_elearning_upload_progress`
- [-] **B163** — `xb_equipment_allocation_approval`
- [-] **B164** — `xb_fleet`, `xb_fleet_base`
- [-] **B165** — `xb_inter_company_base`
- [x] **B166** — `xb_knowledge`, `xb_knowledge_multi_upload`, `xb_knowledge_multicompany`
- [-] **B167** — `xb_kpi_action_plan`, ⚠ `xb_kpi_scorecard`
- [-] **B168** — `xb_ks_dashboard_ninja`
- [-] **B169** — `xb_mail`, `xb_mail_server`, `xb_mail_tracking`
- [-] **B170** — ⚠ `xb_many2many_tags_quick_review`
- [-] **B171** — `xb_material_requisition_approval`
- [-] **B172** — `xb_partner`, `xb_partner_dob`, `xb_partner_extend`, `xb_partner_type`
- [-] **B173** — `xb_portal`
- [x] **B174** — `xb_project_audit`, `xb_project_audit_dashboard`, `xb_project_daily_log`, `xb_project_daily_log_dashboard`, `xb_project_daily_log_qms`, `xb_project_issue_next_stage`, `xb_project_issue_stage_state`, `xb_project_stage_state`
- [-] **B175** — `xb_property`, `xb_property_create_tenant_no_user`
- [-] **B176** — `xb_survey`, `xb_survey_exam`, `xb_survey_jobtest`
- [-] **B177** — `xb_theme_customize`
- [-] **B178** — `xb_tmp_check_company_domain`
- [-] **B179** — `xb_users`, `xb_users_accessible_companies`
- [-] **B180** — `xb_vehicle_booking_approval`
- [-] **B181** — `xb_web_approval`, `xb_web_cohort`, `xb_web_command_palette`, `xb_web_fishbone_diagram`, `xb_web_gantt`, `xb_web_homemenu`, `xb_web_list_rowspan`, `xb_web_list_view`
- [-] **B182** — `xb_web_map`, `xb_web_sankey`, `xb_web_utils`, `xb_web_view_button_server_confirm`
- [-] **B183** — `xb_website`, `xb_website_blog_v2`, `xb_website_cons_kpi_dashboard`, `xb_website_document_v2`, `xb_website_elearning_v2`, `xb_website_event_v2`, `xb_website_forum`, `xb_website_forum_v2`
- [-] **B184** — `xb_website_gallery`, `xb_website_knowledge`, `xb_website_knowledge_v2`, `xb_website_slides_v2`
- [x] **B185** — `xb_workflow`, `xb_workflow_approval`, `xb_workflow_approval_job_role`, ⚠ `xb_workflow_approval_sla`, `xb_workflow_attachment_watermark`, `xb_workflow_dynamic_shift`, `xb_workflow_node_mapping`, `xb_workflow_notification`
- [-] **B186** — ⚠ `xb_workflow_request`, `xb_workflow_requirement_timeline_widget`, `xb_workflow_timeline_widget`

## Khác / Cần phân loại (cc1_* PMS, khách sạn, khác)

- [-] **B187** — `attachment_delete_restrict`
- [x] **B188** — `bryntum_gantt`
- [-] **B189** — `cc1`
- [-] **B190** — `cc1_auth_qrcode`
- [x] **B191** — `cc1_document`
- [-] **B192** — `cc1_equipment_allocation`
- [-] **B193** — `cc1_frm`
- [-] **B194** — `cc1_helpdesk`
- [-] **B195** — `cc1_joint_venture_agreement`
- [-] **B196** — `cc1_mpp_project_import`
- [x] **B197** — `cc1_pa`, `cc1_pa_survey`
- [-] **B198** — `cc1_partner`
- [-] **B199** — `cc1_planning`
- [-] **B200** — `cc1_pms`, `cc1_pms_aggregate`, `cc1_pms_menu`, `cc1_pms_meter`, `cc1_pms_operation`, `cc1_pms_spread_revenue`
- [x] **B201** — `cc1_project`, `cc1_project_issue`, `cc1_project_operation`, `cc1_project_task_import`
- [-] **B202** — `cc1_room`
- [-] **B203** — `cc1_scm`
- [-] **B204** — `cc1_survey`
- [-] **B205** — `cc1_tender`, `cc1_tender_subcontractor_contract`
- [-] **B206** — `cc1_translate_updater`
- [-] **B207** — `cc1_work_task`
- [-] **B208** — `multi_user_switcher_odoo`
- [-] **B209** — `smile_decimal_precision`
- [-] **B210** — `to_web_thousand_sep`
- [-] **B211** — `vehicle_booking`
- [-] **B212** — `viin_pdf_print_preview`
- [-] **B213** — `xb_administrative_region`
- [-] **B214** — `xb_analytic`
- [-] **B215** — `xb_app_deep_link`
- [x] **B216** — `xb_appointment`
- [-] **B217** — `xb_attachment_preview`, `xb_attachment_zip_download`
- [-] **B218** — `xb_auth_oauth`
- [-] **B219** — `xb_backdate`
- [-] **B220** — `xb_binary_document_and_converter`
- [x] **B221** — `xb_business_trip_management`
- [-] **B222** — `xb_chatgpt_integration`
- [-] **B223** — `xb_chatter_filter`
- [-] **B224** — `xb_construction_portal_import_export`
- [-] **B225** — `xb_copy_prev_line`
- [-] **B226** — `xb_currency_conversion_diff`
- [-] **B227** — `xb_dev_fast_login`
- [x] **B228** — `xb_document_storage`
- [-] **B229** — `xb_embed_view`
- [x] **B230** — `xb_equipment_allocation`
- [-] **B231** — `xb_eup_api_connector`, `xb_eup_webhook`
- [-] **B232** — `xb_external_application`
- [x] **B233** — `xb_extract`
- [-] **B234** — `xb_features_activate_inter_company`
- [-] **B235** — `xb_foreign_trade`, `xb_foreign_trade_import`
- [x] **B236** — `xb_helpdesk`
- [-] **B237** — `xb_hten_api_data`, `xb_hten_webhook_ticket`
- [-] **B238** — `xb_i18n_override`
- [-] **B239** — `xb_iframe_client_action`
- [-] **B240** — `xb_internal_reminder`
- [-] **B241** — `xb_intranet_require_login`
- [-] **B242** — `xb_java_bridge`
- [-] **B243** — `xb_job_costsheet_import`
- [-] **B244** — `xb_jobtest`
- [-] **B245** — `xb_log_user_identity`
- [-] **B246** — `xb_manual_currency_exchange_rate`
- [x] **B247** — `xb_material_requisition`
- [-] **B248** — `xb_mcp`
- [-] **B249** — `xb_menu_overview`
- [-] **B250** — `xb_merge`
- [-] **B251** — `xb_mobile_auth_singup`
- [-] **B252** — `xb_office`
- [-] **B253** — `xb_pdf_attachment_watermark`
- [x] **B254** — `xb_planning`
- [x] **B255** — `xb_project`, `xb_project_issue`, `xb_project_task_team`
- [-] **B256** — `xb_qrcode_hash_data`
- [-] **B257** — `xb_resource`
- [-] **B258** — `xb_risk_management`
- [-] **B259** — `xb_room`, `xb_room_companies`
- [-] **B260** — `xb_studio`
- [-] **B261** — `xb_switch_company`
- [-] **B262** — `xb_task_checklist`
- [-] **B263** — `xb_temp_002_contract`
- [-] **B264** — `xb_tmp_check_contract`, `xb_tmp_import_data_from_folder_260330`
- [-] **B265** — `xb_token_expiration`
- [-] **B266** — `xb_ultilities`
- [-] **B267** — `xb_uninstall_modules`
- [-] **B268** — `xb_utm_public_cookie`
- [-] **B269** — `xb_vat_counterpart`

## Việc cần BA quyết định trước khi bắt đầu

1. Có giữ nguyên phạm vi 653 module tùy chỉnh, hay thêm các module bên thứ ba đang dùng nghiệp vụ (ví dụ Probuse, Softhealer)?
2. Nhóm 8 (101 module) gồm cc1_* (PMS khách sạn, tuyển dụng, đấu thầu...) và nhiều module kỹ thuật. Có làm không, hay chỉ ghi nhận tên?
3. Các module giao diện, web utility (`xb_web_*`, `theme_*`) có cần tài liệu nghiệp vụ không? Đề xuất: không, chỉ ghi vào registry.

## Phân hạng module (theo skill, mục 4c)

| Hạng | Ý nghĩa | Số module | Xử lý |
|---|---|---|---|
| A | Chứng từ nghiệp vụ | 68 | Viết tài liệu đầy đủ, gộp theo model |
| B | Phụ, mở rộng nhỏ | 351 | Gom vào tài liệu của chứng từ cha |
| C | Kỹ thuật, giao diện, hotfix | 118 | Chỉ ghi registry |
| X | Không có mã nguồn | 116 | Ghi registry, chờ mã nguồn |

Phân hạng theo nhóm:

| Nhóm | A | B | C | X |
|---|---|---|---|---|
| Kế toán & Tài chính | 19 | 113 | 28 | 8 |
| Mua hàng | 1 | 14 | 2 | 1 |
| Bán hàng | 0 | 12 | 0 | 8 |
| IPC & Dự án thi công | 4 | 8 | 4 | 8 |
| Tồn kho & Sản xuất | 2 | 25 | 2 | 12 |
| Nhân sự & Lương | 19 | 78 | 12 | 6 |
| Hệ thống & Tiện ích | 10 | 56 | 45 | 55 |
| Khác / Cần phân loại (cc1_* PMS, khách sạn, khác) | 13 | 45 | 25 | 18 |

Quy trình rút gọn: trích dữ kiện bằng script, sinh bảng bằng script, chỉ viết phần văn xuôi. Registry sinh từ `modules.json` bằng script. Văn phong theo mục 4b của skill.


## Tiến độ nhóm A Kế toán
- [x] Tài sản cố định (xb_account_asset, hotfix, VN một phần): ke_toan_tai_chinh/models/account_asset_asset.md
- [x] Thanh toán (xb_account_payment): ke_toan_tai_chinh/models/account_payment.md
- [x] Bù trừ công nợ (xb_account_business_offset): ke_toan_tai_chinh/models/account_business_offset.md
- [x] Kết chuyển tự động (xb_account_auto_transfer): ke_toan_tai_chinh/models/account_auto_transfer_model.md
- [x] Bản cầu nối duyệt vay (xb_account_approval_loan): đã viết wizard chọn khế ước và giải ngân. Module không có luồng duyệt riêng, luồng duyệt thuộc đề nghị thanh toán (xem câu hỏi 6 của tài liệu)
- [x] Chi phí và tạm ứng nhân viên (xb_hr_expense, xb_hr_expense_employee_advance_request): `ke_toan_tai_chinh/models/expense_request.md` và `ke_toan_tai_chinh/models/employee_advance.md`, đã bổ sung wizard điều chỉnh duyệt, phân bổ thanh toán và giao việc (mục 4.4, 4.5).
- [x] Hóa đơn điện tử Việt Nam (l10n_vn_xb_edi, l10n_vn_xb_accounting_sinvoice, l10n_vn_xb_einvoice_sync_base): `ke_toan_tai_chinh/models/einvoice_vn.md`, đã bổ sung luồng nhập hóa đơn đầu vào (mục 4.6).
- [x] Kết nối ngân hàng (xb_bank_statememnt_integration): `ke_toan_tai_chinh/models/bank_statement_import.md`, đã bổ sung wizard nhập, ánh xạ cột và kiểm thử (mục 5.4 đến 5.6).
- Đã phân hạng B003–B054 (xem registry). Trạng thái thực (cập nhật 2026-11-07): không còn module hạng A kế toán nào ở trạng thái partial.

## Tiến độ nhóm A Nhân sự & Lương (cập nhật 2026-11-07)
- [x] Kỷ luật nhân viên (xb_hr_discipline, thuộc B111): nhan_su_luong/models/hr_discipline.md
- [x] Khen thưởng nhân viên (xb_hr_award, thuộc B110): nhan_su_luong/models/hr_award.md
- [x] Bảo hiểm phúc lợi (xb_hr_welfare_insurance, thuộc B116): nhan_su_luong/models/hr_welfare_insurance.md
- [x] Nghỉ việc (xb_hr_employee_resign): nhan_su_luong/models/employee_resignation.md
- [x] Hạng A nhóm Nhân sự đã đủ (registry 2026-11-07). Đã có tài liệu: xb_hr_appraisal, xb_hr_contest, xb_hr_contract, xb_hr_employee_advance, xb_hr_discipline, xb_hr_award, xb_hr_welfare_insurance, xb_hr_reclassify, xb_hr_recruitment_request, xb_hr_overtime, xb_hr_manual_attendance, xb_hr_leave_accrual_plan, xb_hr_payroll (nhiều file), cc1_hcm_recruitment, cc1_hr_work_entry, xb_attendance_device, xb_mpr_employee_advance (gom vào cha), cc1_hr_leave_accrual_plan (gom vào cha), xb_hr_manual_attendance_planning (gom vào cha).
- [ ] Hạng B còn lại trong B110, B111, B116 (xb_hr_base, xb_hr_department, ...): gom vào tài liệu cha, chưa làm.
- [ ] Cần quyết định: xb_hr_decision (quyết định nhân sự, kế thừa khen thưởng và kỷ luật) không có trong registry lẫn batch_plan.json (kiểm tra 2026-11-07). Đề xuất thêm vào nhóm Nhân sự, vì các tài liệu kỷ luật và khen thưởng đang phụ thuộc vào nó.

## Tiến độ cập nhật (2026-11-07, đợt 2)
- [x] Quá trình công tác / điều chuyển (xb_hr_reclassify): nhan_su_luong/models/hr_reclassify_employee.md
- [x] Yêu cầu tuyển dụng (xb_hr_recruitment_request): nhan_su_luong/models/hr_recruitment_request.md
- [x] Làm thêm giờ (xb_hr_overtime): nhan_su_luong/models/overtime_plan.md
- [x] Chấm công thủ công (xb_hr_manual_attendance, gồm xb_hr_manual_attendance_planning): nhan_su_luong/models/manual_attendance.md
- [x] Hợp đồng lao động phần mở rộng (xb_hr_contract): nhan_su_luong/models/hr_contract.md
- [x] Cuộc thi nội bộ (xb_hr_contest): nhan_su_luong/models/hr_contest.md
- Hàng đợi hạng A (`work_queue.json`) đã hết. Toàn bộ 67 module hạng A đã có tài liệu hoặc gom vào tài liệu cha. Việc còn lại: module hạng B (gom vào tài liệu cha) và 87 module ngoài kế hoạch.

## Tiến độ cập nhật (2026-11-07, đợt 3)
- [x] Xb_hr_decision (quyết định khen thưởng và kỷ luật): nhan_su_luong/models/hr_decision.md. Đã đăng ký trong registry. Phụ thuộc của tài liệu khen thưởng và kỷ luật nay đã có tài liệu.
- [x] Mục 12 của ke_hoach_chay_tiep: đã bổ sung thuật ngữ vào _registry/glossary.md (Phiếu công, Đợt phiếu công, Mã WBS, Bảng công, Ứng viên, Đăng ký văn phòng phẩm, Kỳ giá vốn sản phẩm, Quyết định, Đã nộp, Đã xác nhận).
- [x] Đã thêm mục Báo cáo liên quan và Câu hỏi thường gặp cho 29 tài liệu thiếu (xem lượt trước). Đã thay dấu gạch dài trong văn xuôi.
- [x] Đã dịch 96 dòng gom tiếng Anh và 78 chuỗi mô tả tiếng Anh trong các file nen_*. Đã bỏ cột tên module khỏi bảng trong 86 file nen_*.
- [x] Đã phân loại lại 56 module kỹ thuật (giao diện, công cụ, menu, mail, báo cáo hạ tầng, addon cộng đồng) sang hạng C, ghi lý do trong trường reclass_note. Cần BA xác nhận danh sách này.
- [x] Đã gom 4 module hạng B có model cha rõ ràng: xb_account_counterpart (account_counterpart), job_costsheet_import (job_cost_sheet), sr_import_attendance_and_leave (attendance_device), cc1_project_task_import (project_task).
- Còn lại: các module hạng B chưa có model cha rõ ràng (xem registry, trạng thái pending_parent và pending_unplanned). Cần BA quyết định phạm vi bên thứ ba (câu hỏi 1 ở trên) trước khi viết tiếp.
- Chưa làm: các câu hỏi quyết định 1 đến 3 ở trên vẫn chờ BA trả lời.

## Tiến độ cập nhật (2026-11-07, đợt 4): kết thúc phần việc có thể làm
- [x] Gom thêm 9 module hạng B vào tài liệu cha (account_payment, job_cost_sheet/job_costing_standard, construction_change_order, progress_report, hr_contract, và l10n_vn_xb_vat_counterpart vào nen_account_account).
- [x] Chuyển 4 module sang hạng C (cc1_work_task, job_order_view_update, xb_construction_portal_import_export, purchase_stock_analytic).
- Còn 14 module hạng B chưa gom, vì chưa có tài liệu cha. Cần viết tài liệu mới trước rồi mới gom:
  - Đối tác (res.partner): xb_partner, xb_partner_extend, xb_partner_dob, cc1_partner, advanced_company_tax_vietnam.
  - Kho và phân tích: stock_analytic, deltatech_picking_transit.
  - Thanh toán tiến độ thi công: odoo_customer_progress_billing (cần đối chiếu với tài liệu IPC).
  - Giai đoạn dự án: odoo_project_phases.
  - Quy trình: xb_workflow_dynamic_shift, xb_inter_company_base.
  - Kế toán: account_move_name_sequence, cc1_account_accountant, l10n_vn_xb_stock_reports (báo cáo kho, cần đưa vào menus/reports).
- Các quyết định của BA vẫn chờ: phạm vi bên thứ ba, danh sách hạng C đợt 3 và 4, và các câu hỏi 2 đến 3 ở trên.

## Tiến độ cập nhật (2026-11-07, đợt 5): rà soát và phân hạng lại
Số liệu theo registry sau đợt này (982 module):
- Hạng A: 75 documented, 3 documented_in_parent. Không còn hạng A nào pending.
- Hạng B: 362 documented_in_parent, 5 pending_parent.
- Hạng C: 183 pending. Hạng X: 153 skipped_no_source. NATIVE: 201 deferred_native.

Việc đã làm:
- [x] Viết `master_data/models/res_partner.md` (đối tác), gom 5 module đối tác và thuế VN vào tài liệu này.
- [x] Chuyển `xb_sale_blanket_order` từ B sang A, documented, vì đã có tài liệu đầy đủ.
- [x] Gán hạng cho các module trước đó chưa có hạng: `account_spread_cost_revenue` và `hotfix_xb_account_asset` (A).
- [x] Phân hạng 18 module `pending_unplanned`: 11 gom vào tài liệu cha (B), 3 ghi C, 1 ghi X (không có mã nguồn), 3 còn B pending_parent. Hai module B pending_parent cũ (`cc1_account_accountant`, `l10n_vn_xb_stock_reports`) chuyển sang C.
- [x] Đối chiếu `xb_sale`, `xb_purchase`: giữ B, vì phần mở rộng nhỏ, quy trình gốc thuộc Odoo. Chờ BA quyết định có viết tài liệu đơn bán và đơn mua đầy đủ không.

Còn lại:
- B pending_parent: `odoo_project_phases`, `project_meeting_minutes`, `xb_workflow_dynamic_shift`, `xb_inter_company_base` (chưa có tài liệu cha) và `project_role` (có 3 model mới, có thể là hạng A, chờ BA xác nhận).
- Quyết định của BA về phạm vi bên thứ ba, nhóm 8 và module giao diện vẫn chờ.
- Tra cứu mã số thuế trong `advanced_company_tax_vietnam` gửi mã sang dịch vụ bên ngoài. Cần BA quyết định (xem `master_data/models/res_partner.md`, mục 11).

## Tiến độ cập nhật (2026-11-07, đợt 6): đóng các việc còn lại
Số liệu registry sau đợt này (982 module): A documented 76, A documented_in_parent 3, B documented_in_parent 366, B pending_parent 0, C pending 183, X skipped_no_source 153, NATIVE deferred_native 201.

- [x] Hạng A `project_role` (vai trò và phân công dự án): `du_an_thi_cong/models/project_role.md`. Có ba model và quy tắc chặn riêng, không có trạng thái. Nhãn tiếng Việt chưa có bản dịch, cần BA xác nhận.
- [x] Gom `odoo_project_phases` vào `du_an_thi_cong/models/project_task.md`, `project_meeting_minutes` vào `du_an_thi_cong/models/job_costing.md`, `xb_workflow_dynamic_shift` vào `he_thong_cntt/models/workflow_config.md`.
- [x] Viết `hanh_chinh/models/inter_company_settings.md` làm tài liệu cha cho `xb_inter_company_base`.
- [x] Bổ sung tên module kỹ thuật vào các tài liệu `nen_*` và tài liệu cha vừa cập nhật.
- Hàng đợi B pending_parent đã hết.

Còn lại, cần quyết định của BA:
- Đơn bán và đơn mua có cần tài liệu nghiệp vụ đầy đủ không. Phần quy trình gốc nằm trong Odoo, không có mã trong thư mục nguồn của Xboss.
- Phạm vi bên thứ ba, nhóm 8 (101 module), module giao diện `xb_web_*` và `theme_*`.
- Tra cứu mã số thuế gửi dữ liệu sang dịch vụ bên ngoài (`master_data/models/res_partner.md`, mục 11, câu hỏi 8).
