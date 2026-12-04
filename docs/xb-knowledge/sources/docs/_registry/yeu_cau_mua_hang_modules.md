# Module liên quan đến Yêu cầu mua hàng (material.purchase.requisition, material.purchase.requisition.line)

Danh sách lập ngày 2026-11-20 từ mã nguồn `xboss-odoo`. Tài liệu đích: `mua_hang/models/material_purchase_requisition.md`.
Phân hạng theo mục 4c của skill: A (chứng từ nghiệp vụ, đã có mục riêng trong tài liệu), B (mở rộng, gom vào tài liệu cha), C (kỹ thuật, hotfix, báo cáo phụ).

## Module định nghĩa model gốc

| Module | Version | Depends (rút gọn) | Vai trò | Phân hạng | Trạng thái |
|---|---|---|---|---|---|
| material_purchase_requisitions | 10.9.16 | stock, hr, purchase | Định nghĩa `material.purchase.requisition` và `material.purchase.requisition.line`: trạng thái, nút, phiếu kho, đơn mua, nhóm quyền, quy tắc bản ghi, báo cáo gốc. Không có thư mục i18n (chưa có bản dịch tiếng Việt). | A | Đã có tài liệu, cần viết lại theo bản gộp |

## Module mở rộng model (có thêm trường, nút, hoặc ghi đè hàm)

| Module | Version | Depends (rút gọn) | Vai trò với yêu cầu | Phân hạng | Trạng thái |
|---|---|---|---|---|---|
| xb_job_costing_management | 17.0.0.0.97 | job_costing_* (nhiều module), material_requisition_cost_sheet, job_order_material_requisition, xb_purchase_requisition_request, xb_workflow_request | Lớn nhất. Thêm công trình/dự án/hạng mục, kế hoạch vật tư (kiểm tra số lượng khi xác nhận), chọn dòng từ kế hoạch, ghi đè tạo phiếu kho và đơn mua, khung hợp đồng (blanket order), tải dòng từ Excel, catalog sản phẩm. | A | Đã viết trong bản gộp |
| xb_mpr_employee_advance | 17.0.0.0.19 | xb_hr_expense_employee_advance_request, xb_job_costing_management, xb_hr_expense_advance_opening, xb_hr_expense_analytic | Thêm loại dòng "Đề nghị tạm ứng", nút tạo đề nghị tạm ứng, nút yêu cầu thanh toán tạm ứng, liên kết với phiếu tạm ứng nhân viên. | A (mở rộng lớn) | Đã viết trong bản gộp |
| xb_account_asset_mpr | 17.0.0.0.5 | xb_job_costing_management | Thêm "Loại hình mua sắm" (hàng hóa/vật liệu, tài sản/công cụ, dịch vụ), ràng buộc bắt buộc sản phẩm, ràng buộc đơn vị tính cùng nhóm với sản phẩm. | B | Gom vào tài liệu cha |
| xb_account_asset_tool | 17.0.0.0.3 | xb_account_asset, xb_account_asset_mpr, material_purchase_requisitions, purchase, stock_account | Phần kế toán tài sản và công cụ gắn với yêu cầu. Chưa đọc chi tiết. | B | Gom vào tài liệu cha; cần đọc thêm |
| xb_job_costing_management_manufacturer | 17.0.0.0.7 | xb_job_costing_management, xb_product_manufacturer, xb_product_manufacturer_secondary_uom | Thêm nhà sản xuất, barem, đơn vị phụ trên dòng yêu cầu; wizard yêu cầu riêng. | B | Gom vào tài liệu cha |
| material_requisition_cost_sheet | 8.6.1 | odoo_job_costing_management | Liên kết dòng yêu cầu với dòng bảng chi phí công trình, ghi đè tạo đơn mua theo dòng. | B | Gom vào tài liệu cha |
| subcontractor_job_cost_sheet_validation | 1.1.2 | subcontractor_cost_lines, material_requisition_cost_sheet | Thêm kiểm tra trên dòng yêu cầu của nhà thầu phụ. Chưa đọc chi tiết. | B | Gom vào tài liệu cha; cần đọc thêm |
| analytic_distribution_extended | 2.2.4 | analytic, material_purchase_requisitions, xb_account_asset | Phân bổ phân tích trên dòng yêu cầu. | B | Gom vào tài liệu cha |
| asset_mro_maintenance_management | 9.9.1 | stock, maintenance, hr_maintenance, material_purchase_requisitions | Gắn yêu cầu với yêu cầu bảo trì (maintenance request). | B | Gom vào tài liệu cha |
| odoo_job_costing_management | 4.3.6 | sale, project, hr_timesheet, purchase, stock, stock_account, material_purchase_requisitions | Module nền của bảng chi phí công trình. Khai báo lại yêu cầu mua hàng trong phần liên quan đến công việc. Chưa đọc chi tiết. | B | Gom vào tài liệu cha |
| job_order_material_requisition | 7.1.7 | material_purchase_requisitions, odoo_job_costing_management | Khai báo wizard `material.purchase.requisition.wizard` (tạo đặt trước tồn kho từ lệnh công trình). | B | Gom vào tài liệu cha; wizard có thể tách file riêng |
| cc1_requisition_report | 17.0.0.0.9 | xb_job_costing_management, xb_job_costing_management_manufacturer, xb_purchase_line_numbering, cc1_report | Mẫu in yêu cầu mua hàng, mẫu in đơn mua và bảng đánh giá chọn nhà cung cấp. | B | Gom vào mục báo cáo |
| mpr_portal | 17.0.1.0.1 | portal, website, material_purchase_requisitions, xb_job_costing_management, cc1_requisition_report | Cổng khách hàng/nhân viên tạo yêu cầu mua hàng theo công trình và gói thầu. | B | Gom vào tài liệu cha |
| xb_construction_portal_import_export | 17.0.1.0.4 | portal, web, base_import, mpr_portal và các module portal khác | Nhập xuất dữ liệu cổng. Chỉ liên quan gián tiếp đến yêu cầu. | C | Không viết riêng |
| job_costing_volumn_trend | 5.1.5 | odoo_job_costing_management, material_requisition_cost_sheet | Báo cáo xu hướng khối lượng công trình, có đọc dữ liệu yêu cầu. Chưa đọc chi tiết. | C | Không viết riêng; ghi chú trong báo cáo |

## Hotfix (ghi đè bổ sung)

| Module | Version | Depends | Ghi đè | Phân hạng | Ghi chú |
|---|---|---|---|---|---|
| hotfix_cc1_requisition_report | 17.0.1.0.1 | cc1_requisition_report | Hàm in báo cáo: làm tròn số lượng theo độ chính xác đơn vị | C | Xem mục báo cáo |
| hotfix_xb_job_costing_management | 17.0.0.0.1 | xb_job_costing_management | Hàm cập nhật kế hoạch vật tư khi xóa yêu cầu | C | Cần BA xác nhận: khác với bản trong module gốc |
| hotfix_xb_job_costing_management_5 | 17.0.0.0.1 | xb_job_costing_management | Hàm tạo đơn mua: thêm thông báo lỗi, khác bản trong module gốc | C | Cần BA xác nhận thứ tự ghi đè |
| hotfix_xb_job_costing_management_7 | 17.0.0.0.1 | xb_job_costing_management | Trường mã sản phẩm trên dòng yêu cầu được tính lại | C | |

## Đã loại khỏi danh sách
- Các file chỉ có chuỗi tên model trong `tests/`, `static/` hoặc `i18n/`.
- `xb_mpr_employee_advance` có thêm tệp `models/employee_advance.py` và `models/hr_expense.py`, đều thuộc module đã liệt kê ở trên, không tạo thêm module mới.

## Thứ tự depends rút gọn
material_purchase_requisitions → xb_job_costing_management → (xb_job_costing_management_manufacturer, xb_mpr_employee_advance, xb_account_asset_mpr → xb_account_asset_tool) → cc1_requisition_report → mpr_portal; hotfix sau cùng.
