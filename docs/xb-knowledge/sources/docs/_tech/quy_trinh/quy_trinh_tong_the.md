---
title: Hồ sơ kỹ thuật - Quy trình tổng thể Trading và Construction
loai: tech
lien_ket: ../../quy_trinh/quy_trinh_tong_the.md
do_tin_cay: Code
cap_nhat: 2026-11-29
---
# Hồ sơ kỹ thuật: Quy trình tổng thể Trading và Construction

Bằng chứng cho [quy_trinh_tong_the.md](../../quy_trinh/quy_trinh_tong_the.md). Đường dẫn tương đối so với `xboss-odoo/pms-scm-frm/`, trừ khi bắt đầu bằng `hotfix/`. Chưa chạy trên giao diện; module nào thực sự được cài phụ thuộc cơ sở dữ liệu `[?]`.

## 1. Luồng Trading: bước, model, điểm nối

| # | Bước sơ đồ | Model | Nút / hàm tạo chứng từ kế tiếp | Trường liên kết | Kiểm soát |
|---|---|---|---|---|---|
| T0 | Lập ngân sách năm | `crossovered.budget`, `crossovered.budget.line` | Confirm/Validate/Revise `xb_account_budget/models/crossovered_budget.py:166-211`; tạo từ PAKD: wizard `jobcostsheet.budget.xb.custom` `xb_account_budget_job_costing/wizard/job_costsheet_budget.py:46` | `crossovered.budget.custom_costsheet_id` (`xb_account_budget_job_costing/models/job_costing.py:23`); khớp dòng PO theo tài khoản phân tích `xb_account_budget/models/purchase_order_line.py:26-47` | Đã cam kết / vượt ngân sách tính ở `crossovered_budget_line.py:165-205`, không chặn |
| T1 | Tiếp nhận yêu cầu | `sale.order` | `action_create_job_cost_sheet` `xb_job_costing_management/models/sale_order.py:68-83`; đơn thép kiểm `_check_steel_order_lines` `cc1_sale_order_type_trading/models/sale_order.py:11-43`; nút ẩn khi `job_costing_count > 0` (`views/sale_order_views.xml:22`) | `job.costing.sale_order_id` (`job_costing.py:12`), `job.cost.line.sale_line_id` (`job_cost_line.py:20`), `business_type='trading'` | Một PAKD / SO (`sale_order.py:71`), đếm cả PAKD đã hủy |
| T2 | Lập PAKD, gửi báo giá | `job.costing`, `job.cost.line` | Create PR `action_create_material_requisition` `job_costing.py:257-268`, `invisible="state != 'draft'"` (`views/job_costing_views.xml:69-70`); wizard `wizards/material_purchase_requisition_wizard.py:114-148`; Update Quotation `action_update_sale_price` `job_costing.py:250-255`; trạng thái là setter thuần `odoo_job_costing_management/models/job_costing.py:257-296` | `material.purchase.requisition.line.custom_job_costing_id/custom_job_costing_line_id`, `job.cost.line.requisition_line` | Chỉ kiểm sản phẩm mua được (`job_costing.py:259-261`); Update Cost/Unit chép giá PO vào PAKD `wizards/job_costing_update_cost_unit_wizard.py:11-22` |
| T3 | YC mua hàng / HĐ khung | `material.purchase.requisition`; `purchase.requisition` (blanket) | Duyệt `material_purchase_requisitions/models/purchase_requisition.py:208-245`, override `xb_job_costing_management/models/material_purchase_requisition.py:189-206`; wizard `request.mpr.line.wizard` `wizards/request_mpr_line.py:26-41` → `request_purchase` `material_purchase_requisition.py:298-347` (1 PO / NCC, giá HĐ khung `:248-254`) | `purchase.order.custom_requisition_id`, `purchase.order.line.custom_requisition_line_id`, `job_cost_id/job_cost_line_id` (`material_requisition_cost_sheet/models/material_purchase_requisition.py:10-16`), `purchase.order.requisition_id` | `_check_plan_qty` (`material_purchase_requisition_line.py:300-310`) chỉ với dòng có `material_plan_id`; vượt PAKD chỉ tô màu (`:201-220`) |
| T4 | KH xác nhận | `sale.order.action_confirm` (core) | Tạo phiếu giao | - | Không ràng với PAKD/PR/PO |
| T5 | Đàm phán HĐMB | `purchase.order` RFQ | Sinh từ `request_purchase` | `custom_requisition_id`, `contract_project_id`, `business_type` | Activity "Exception Purchase Order Creation" trên SO (`xb_job_costing_management/models/purchase_order.py:213-285`, `438-485`) |
| T6 | HT kiểm tra dự toán chi phí | `purchase.order.line` | - | `job_cost_line_id` | `_compute_show_highlight_color` `purchase_order.py:404-418` (đỏ/cam), không raise |
| T7 | Phê duyệt ký HĐ | `purchase.order` | `button_approve` vá `purchase_order.py:13-21` (manual_receipt); `button_receipt` `:301-313`; activity SO `:289-293` | - | Duyệt 2 bước core + workflow cấu hình DB `xb_workflow/models/workflow_config.py:508` `[?]` |
| T8 | Đề nghị TƯ NCC | `hr.expense.sheet` (vendor) | `action_create_purchase_advance_payment_request` `xb_workflow_request/models/purchase_order.py:37-50` → `xb_workflow_request/wizard/workflow_request_wizard.py:38-56` → `xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:1058-1100` | `hr.expense.purchase_id`, `account.payment.purchase_id` (`sh_register_payment_so_po/models/payment.py:10`) | Tạm ứng ≤ tổng PO lúc trình `hr_expense_sheet.py:1252-1261` (gọi `:1337`) trừ `allow_over_origin_amount`; wizard ≤ còn lại `sh_register_payment_so_po/wizard/payment_wizard.py:59-66` |
| T9 | HT kiểm tra ngân sách | `purchase.order.line` | - | phân tích ↔ dòng ngân sách | `is_above_budget/is_above_threshold` `xb_account_budget/models/purchase_order_line.py:49-56`, chỉ dùng trong view `xb_account_budget/views/purchase_order_views.xml:11-23`, `xb_job_costing_management/views/purchase_order_views.xml:238-300` |
| T10 | Nhập kho | `stock.picking` incoming | Tự sinh khi duyệt hoặc thủ công | `stock.move.purchase_line_id` | Activity lệch nhận về SO `xb_job_costing_management/models/stock_picking.py:41-83`, `models/stock_move.py:10-40`; ngày bill ≥ ngày nhận `xb_purchase_cost_tracking/models/account_move.py:9-40` (chỉ khi có cờ context) |
| T11 | Giao hàng | `stock.picking` outgoing | Core | `stock.move.sale_line_id` | Chỉ giữ lô nhận từ PO cùng chuỗi PAKD `xb_trading_out_lot_restriction/models/stock_move.py:8-50` |
| T12 | Nhập HĐ NCC | `account.move` in_invoice | `action_open_picking_invoice_wizard` `xb_stock_picking_invoice/models/purchase_order.py:11-74` | `purchase_line_id`, `job_cost_line_id` | SL ≤ có thể xuất `xb_stock_picking_invoice/wizard/stock_picking_invoice_wizard.py:86-95`; lệch giá → lớp định giá + activity `xb_purchase_stock/models/account_move.py:7-126` |
| T13 | TT NCC | `hr.expense.sheet` → `account.payment` | `workflow_request_wizard.py:57-83` | `outstanding_line_id` | Không duyệt khi bill nháp `hr_expense_sheet.py:1104-1108`; đã trả ≤ tạm ứng `:1461` |
| T14 | Xuất HĐ KH | `account.move` out_invoice | `xb_stock_picking_invoice/models/sale_order.py:10-22`; đường 2: `odoo_job_costing_progress_billing/wizard/jobcost_invoice.py:66-174` | `sale_line_ids`, `picking_ids` | Không chặn xuất trùng giữa 2 đường |
| T15 | Ghi nhận TT | `account.payment` | Core; tạm ứng SO `sh_register_payment_so_po` | `account.payment.sale_id` | Tự cấn trừ khi `auto_paid_adv_payment_so` `sh_register_payment_so_po/models/account_move.py:13-18` |

### 1.1 Liên công ty
| Hạng mục | Bằng chứng |
|---|---|
| Module | `xb_inter_company_base`, `xb_inter_company_invoice`, `xb_inter_company_sale_purchase(_stock, _contract)`, `xb_features_activate_inter_company`; không module trading/PAKD nào phụ thuộc |
| SO → PO | `create_if_not_exist_inter_company_purchase_order` / `inter_company_create_purchase_order` `xb_inter_company_sale_purchase/models/sale_order.py:26-89`; cũng chạy khi gửi email `:12-17` |
| PO → SO | `_generate_inter_comp_sale_order` `purchase_order.py:31-63`, `72-141` |
| Hóa đơn | `xb_inter_company_sale_purchase/models/account_move.py:7-20`; chặn bill PO tự sinh `purchase_order.py:143-147` |
| Hủy | Chỉ nhắn chatter `sale_order.py:19-24`, `purchase_order.py:13-18` |
| Lỗi | `action_invoice_create` `sale_order.py:111-115` là tên hàm Odoo ≤12, Odoo 17 không gọi (đã kiểm lại 2026-11-29); `button_approve` không kiểm `company_id.inter_company_sale_purchase` `purchase_order.py:53`; điều kiện `button_confirm` bị comment `:42-45` |

## 2. Luồng Construction: bước, model, điểm nối

| # | Bước sơ đồ | Model | Nút / hàm | Trường liên kết |
|---|---|---|---|---|
| C1 | Khởi tạo dự án | `project.project` | Nút Job Cost / Job Order chỉ mở form trống `job_costing_dashboard/models/project.py:85,106` (view `xb_job_costing_management/views/project_views.xml:468,472`) | `contract_project_id` trên SO/PO, `subcontractor_contract_ids` (`xb_job_costing_management/models/project_project.py:28`), `custom_customer_contractor_ids`, `custom_appendices_ids` (`project_creation_contract_change_order/models/project_project.py:20-31`) |
| C2 | HĐ AB | `sale.order` `is_customer_contract` | Confirm core; `action_create_job_cost_sheet` `xb_job_costing_management/models/sale_order.py:68` (≤1, `:72`) | `contract_project_id`, `job_costing.sale_order_id` |
| C2b | PLHĐ AB | `construction.change.order`, `sale.amendment` | Change order `construction_contracting_change_order/models/construction_change_order.py:249-276`, `create_saleorder` `:343` sinh báo giá mới; amendment `amendment_base/models/contract_amendment_abstract.py:112-128` | `custom_customer_contract_id`, `appendix_version` (`sale_customer_contract_extend/models/change_order.py:9-34`) |
| C3 | TƯ / TT CĐT | `sale.order.advance.line`, `account.move` | Down payment core (`sale_order_views.xml:96-97`); `advance_payment_amount` `sale_customer_contract_odoo/models/customer_contract.py:76-79` | `accumulated_recovered` `xb_account_ipc/models/advance_tracking_mixin.py:43-49` |
| C4 | Lệnh thi công | `project.task` `is_job_order` | Mở từ dự án; `action_open_job_order` `xb_job_costing_management/models/job_costing.py:282` chỉ liệt kê | `job_cost_id`, `custom_sale_order_id` (`project_task.py:122,129`) |
| C5 | PAKD / dự toán | `job.costing`, `job.cost.line` | Trạng thái `odoo_job_costing_management/models/job_costing.py:257-296`; revision `xb_job_costing_management/models/job_costing.py:175-240` | `project_id`, `task_id`, `sale_order_id`, `previous/next_jobcost_revision_id` |
| C6 | Ngân sách | `crossovered.budget(.line)` | Wizard `xb_account_budget_job_costing/wizard/job_costsheet_budget.py:46` (nút `views/cost_sheet_view.xml:14`); duyệt `xb_account_budget/models/crossovered_budget.py:166-175` | `custom_costsheet_id`, `job.cost.line.custom_budget_line_id`; sửa dòng PAKD ghi lại `planned_amount` `xb_account_budget_job_costing/models/job_cost_line.py:37-41` |
| C7 | Gói thầu phụ | `project.task` `is_subcontractor_joborder`, `custom.contract.po.line` | `job_order_subcontracting/wizard/sub_contractor.py:29`; `action_fetch_job_cost_line` `project_task.py:193` | `job_cost_id/job_cost_line_id` |
| C8 | HĐ BB' | `purchase.order` `is_sub_contract` | `action_create_subcontractor_contract` `project_task.py:236` (chép liên kết `:200-234`); từ PO `subcontractor_contract.py:80`; phụ lục `action_create_appendix` `purchase_order.py:165` | `subcontractor_id`, `main_contract_id`, `contract_state` (`purchase_order.py:130-138`) |
| C9 | TƯ NTP | `hr.expense.sheet`, `account.payment` | `xb_workflow_request/models/purchase_order.py:37`; `advance_payment_ids` `xb_purchase_order_advance/models/purchase_order.py:7-22` | `purchase.order.advance.line` |
| C10 | YC vật tư / TƯ BĐH | `material.purchase.requisition`, `employee.advance` | Từ PAKD `job_costing.py:257`; từ lệnh thi công `project_task.py:247`; → PO `material_purchase_requisition.py:298`; → điều chuyển `:263`; → tạm ứng NV `xb_mpr_employee_advance/models/material_purchase_requisition.py:39` | `custom_job_costing_line_id`, `material_plan_id`, `job_cost_line_id` |
| C11 | Mua hàng | `purchase.order` | Core; `button_receipt` `purchase_order.py:301` | `job_cost_line_id`, `analytic_distribution` |
| C12 | Nhập kho / xuất công trình | `stock.picking` | Loại nhập dự án `purchase_order.py:114-128`; xuất công trình `material_purchase_requisition.py:231-238` | `project_id`, `ipc_id/return_ipc_id` (`stock_picking.py:16-17`) |
| C13 | Báo cáo sản lượng | `project.progress.report`, `task.deliverable.custom` | `xb_job_deliverable/models/purchase_order.py:18`; trạng thái `project_progress_report.py:193-207`; duyệt → `complete_qty` `xb_job_deliverable/models/sale_order_line.py:11-14`, `purchase_order_line.py:11-17` | `sale_order_line_id/purchase_order_line_id` |
| C14 | IPC AB | `construction.ipc` `is_customer_ipc` | `sale_customer_contract_odoo/wizard/customer_contract_ipc.py:51`; SL = complete_qty - đã IPC `xb_account_ipc/models/sale_order.py:67-86` | `sale_order_id`, `boq_line_ids.sale_order_line_id` |
| C15 | HĐ bán CĐT | `account.move` | `xb_account_ipc/models/construction_ipc.py:699` → `xb_account_ipc/wizard/create_invoice_wizard.py:295` | `custom_construction_ipc_id` |
| C16 | IPC BB' | `construction.ipc` vendor | `xb_account_ipc/wizard/purchase_vendor_ipc_wizard.py:94`; chuyển lũy kế `:105-111`; SL `xb_account_ipc/models/purchase_order.py:122-148`; giữ lại `:40-67` | `purchase_order_id`, `contractor_id`, `picking_ids` |
| C17 | HĐ NTP, thanh toán NTP | `account.move`, `hr.expense.sheet` | Wizard như C15; `action_create_move_payment_request` `xb_workflow_request_ipc/models/construction_ipc.py:49` | `custom_construction_ipc_id` |

### 2.1 Kiểm soát
| Kiểm soát | Kết quả | Bằng chứng |
|---|---|---|
| YC vật tư vượt định mức kế hoạch | Chặn | `xb_job_costing_management/models/material_purchase_requisition.py:189-206`, `material_purchase_requisition_line.py:300-310` |
| YC vật tư / PO / HĐ NTP vượt dòng PAKD | Tô màu | `subcontractor_job_cost_sheet_validation/models/material_purchase_requisition_line.py:18-33`, `purchase_order_line.py:44-77` |
| PO vượt ngân sách | Tô màu | `xb_account_budget/models/purchase_order_line.py:9-11` |
| TƯ BĐH vượt dòng PAKD | Cờ `over_advance_committed` | `xb_mpr_employee_advance/models/job_cost_line.py:35-55` |
| Chi phí thực tế PAKD | Từ PO đã xác nhận, bill đã ghi sổ, timesheet; không từ xuất kho | `job_costing_cost_actual/models/job_cost_line.py:13-112`, `stock_analytic/models/stock_move.py:27-45` |
| Giữ lại / thu hồi trên IPC | Bút toán riêng `create_manual_entries`, tự đối trừ khi ghi sổ | `construction_ipc.py:516-528`, `xb_account_ipc/models/account_move.py`, `hotfix/hotfix_xb_account_ipc_10` |

## 3. Bằng chứng phát hiện HT-QT

| Mã | Bằng chứng |
|---|---|
| HT-QT-01 | Xem T6, T9, mục 2.1. Không có `UserError` so tiền PO với PAKD hoặc ngân sách (đã grep `budget`, `exceed`, `vượt`) |
| HT-QT-02 | `xb_account_ipc/wizard/create_invoice_wizard.py:295` `action_create_invoice` kế thừa `ipc.invoice.create.wizard` nhưng không gọi `super()`; kiểm tra "Total deductions ... exceed" nằm ở bản gốc `odoo_customer_vendor_ipc/wizard/create_invoice_wizard.py:87`, đoạn raise ~`:200` (đã đọc lại 2026-11-29) |
| HT-QT-03 | `views/job_costing_views.xml:69-70` `invisible="state != 'draft'"` (đã đọc lại) |
| HT-QT-04 | `wizards/job_costing_update_cost_unit_wizard.py:11-22` |
| HT-QT-05 | `job_costing.py:250-255` ghi `sale_line_id.price_unit` không kiểm trạng thái SO |
| HT-QT-06 | Không có override `action_cancel` SO trong module trading; `odoo_job_costing_management/models/job_costing.py:291-296`; `sale_order.py:71` |
| HT-QT-07 | `xb_trading_out_lot_restriction/models/stock_move.py:33-48` `[?]` chưa thử |
| HT-QT-08 | `xb_stock_picking_invoice/models/sale_order.py:10-22` và `odoo_job_costing_progress_billing/wizard/jobcost_invoice.py:66-174` |
| HT-QT-09 | `xb_purchase_stock/models/account_move.py:7-126` |
| HT-QT-10 | Mục 1.1 |
| HT-QT-11 | `construction_change_order.py:343`; `contract_amendment_import.py:265-273` chỉ mang trường, không cập nhật `job.costing` |
| HT-QT-12 | `task_deliverable_custom.py:92-103`; `construction_ipc.py:155` chỉ có `_check_advance_percentage` |
| HT-QT-13 | Giai đoạn `is_cancel` chỉ ẩn nút; xóa bị chặn `ipc_interim_payment_certificates_odoo/models/ipc.py:214-217`; điều chỉnh `construction_ipc.py:479-489`, `create_invoice_wizard.py:201-236` |
| HT-QT-14 | `purchase_order_retention.py:34-38` chỉ có `amount_paid` |
| HT-QT-15 | `button_cancel` `xb_job_costing_management/models/purchase_order.py` ~l.294 chỉ tạo activity |
| HT-QT-16 | Mục 2.1, dòng Chi phí thực tế |
| HT-QT-17 | `xb_job_costing_management/wizards/purchase_vendor_ipc_wizard.py:25-36` (chỉ trả NCC) |
| HT-QT-18 | `job_costing.py:175-240`; `job_costsheet_budget.py:63-82` |
| HT-QT-19 | `hotfix/hotfix_xb_job_costing_management_5/models/material_purchase_requisition.py:9` định nghĩa `request_purchase` thiếu tham số `blanket_order`; gọi tại `wizards/request_mpr_line.py:37` `[?]` hotfix có cài không |
| HT-QT-20 | `advance_recovery_completed`, `remaining_amount` hiển thị `odoo_customer_vendor_ipc/models/ipc.py:161-167`, `advance_tracking_mixin.py:38-41` |
| HT-QT-21 | `sh_register_payment_so_po/models/account_move.py:13-25` dùng `line_ids[0]...sale_line_ids[0]` |
| HT-QT-22 | Không có liên kết bill NCC ↔ phiếu giao / hóa đơn KH (đã tìm) |
| HT-QT-23 | Giai đoạn "Paid" của IPC gán tay; `odoo_customer_vendor_ipc/models/ipc.py:197+` |
