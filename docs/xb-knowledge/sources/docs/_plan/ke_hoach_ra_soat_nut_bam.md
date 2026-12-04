# Kế hoạch rà soát nút bấm trong views & Python, bổ sung mô tả nút

Cập nhật: 2026-11-07. Written for: BA và người phụ trách tài liệu theo dõi tiến độ.

## 1. Vấn đề
163 file `models/*.md` đã viết. Trong đó 82-84 file là tài liệu "mở rộng" (model phụ, tier B theo mục 4c của skill `xb-module-docs`) được sinh bằng script gom trường (`attach_b_modules.py`). Các file này **chỉ liệt kê trường thêm**, có câu cố định "chưa đọc logic thay đổi" / "theo quy trình viết tài liệu" — nghĩa là **chưa từng kiểm tra views (nút) và Python (action/compute) của các module mở rộng**. 48 file chứng từ lớn (tier A) đã có mục nút bấm/công thức, không thuộc phạm vi đợt này (có thể rà lại ở Giai đoạn 3 nếu cần).

## 2. Đã quét trước để thu hẹp phạm vi (tránh đọc tay toàn bộ)
Đã chạy script quét: lấy toàn bộ module ghi ở dòng "Module mở rộng (tên kỹ thuật)" của mỗi file phụ, rồi grep `<button` trong `views/*.xml` và `def action_*` / `def button_*` trong `models|wizard|wizards/*.py` của từng module trong `xboss-odoo`.

Kết quả:
- 84 file có dòng "Module mở rộng", tổng cộng 189 module duy nhất.
- 92/189 module có khả năng liên quan đến nút (có `<button` hoặc định nghĩa `action_*`/`button_*`).
- **47/84 file** có ít nhất một module khả năng liên quan nút → cần đọc kỹ.
- **37/84 file** không có module nào khả năng liên quan nút → chỉ cần sửa văn phong (xoá câu "theo quy trình viết tài liệu", ghi rõ "không thêm nút riêng, dùng nút của model gốc").

Lưu ý: "khả năng liên quan" là lọc thô theo tên module (module có thể chạm nhiều model, nút tìm được có thể không thuộc đúng model của file này). Mỗi file trong danh sách 47 vẫn phải xác minh lại bằng cách đọc đúng view/model liên quan, không suy ra chỉ từ số liệu quét.

## 3. Quy trình cho một file (nhóm 47 file cần đọc)
1. Lấy danh sách module mở rộng từ dòng "Module mở rộng" của file.
2. Chạy `DIGEST_MODULES=<các module đó> python3 _plan/tools/digest.py <model_name>` để lấy `fields`, `methods` (có `decorators`), `views.buttons`, `patches_same_name` (ghi đè bằng gán trực tiếp).
3. Với mỗi button trong `views.buttons`: xác nhận `module` sinh ra nó có nằm trong danh sách module mở rộng của file này không (loại bỏ nút do module khác/Odoo gốc sinh).
4. Với mỗi nút còn lại: đọc hàm Python tương ứng (`action_*`/`button_*`) để biết nó làm gì (đổi trạng thái, tạo bản ghi liên quan, gọi wizard...). Nếu hàm có `@api.depends` hoặc tham chiếu đến trường tính bằng công thức, đọc và ghi lại công thức bằng lời + ví dụ minh họa.
5. Đọc view XML gốc (không chỉ regex) để lấy điều kiện `invisible`/`states` đầy đủ nếu phức tạp (nhiều điều kiện nối `or`/`and`, hoặc trong `attrs`).
6. Lấy nhãn tiếng Việt của nút qua `po_labels.py` cho các module liên quan (mục 4a của skill).
7. Viết bổ sung vào file: thêm đoạn ngắn "Nút bấm liên quan" (không viết lại toàn bộ chứng từ gốc, chỉ phần do module mở rộng thêm/đổi), theo đúng văn phong mục 4b. Nếu nút đổi công thức/tính toán, thêm vào đúng chỗ trong bảng trường hoặc một đoạn "Công thức" ngắn.
8. Nếu không tìm thấy nút nào thực sự thuộc file này (toàn bộ là dương tính giả) → xử lý như file "sạch" ở mục 4.
9. Cập nhật `_registry/provenance.json` nếu thêm mục mới do module nào đóng góp (ghi "nút" vào danh sách chủ đề của module đó).

## 4. Quy trình cho file "sạch" (37 file)
1. Xác nhận lại bằng một lệnh grep nhanh đúng model trong view của từng module mở rộng (phòng trường hợp quét thô bỏ sót do đặt tên khác chuẩn `action_`/`button_`, ví dụ `def write`/`def create` ẩn logic nút qua trường trạng thái).
2. Nếu đúng là không có nút riêng: xoá câu "theo quy trình viết tài liệu", viết lại câu giới thiệu theo mục 4b, không thêm mục nút.
3. Đánh dấu [x] trong bảng tiến độ mục 6.

## 5. Chia đợt (8 file/đợt, theo đúng quy ước đang dùng trong `ke_hoach_ra_soat_tung_file.md`)

Nhóm 47 file cần đọc kỹ, ưu tiên theo số module (nhiều module = nhiều khả năng có nút, giá trị cao hơn):

**Đợt N1 (ưu tiên cao nhất, tách riêng vì rất nhiều module):**
- nen_account_move.md (21 module mở rộng — có thể cần tách thành 2-3 buổi làm)

**Đợt N2:**
nen_account_report.md, nen_stock_move.md, nen_stock_picking.md, nen_project_project.md, nen_hr_employee.md, nen_account_move_line.md, nen_hr_department.md

**Đợt N3:**
nen_product_category.md, nen_log_workflow_trans.md, nen_hr_attendance.md, nen_account_account.md, nen_account_journal.md, nen_construction_ipc.md, nen_account_chart_template.md, nen_administrative_region.md

**Đợt N4:**
nen_planning_sheet.md, nen_survey_survey.md, nen_external_application.md, nen_room_booking.md, nen_account_analytic_account.md, nen_push_notification_log_history.md, nen_account_analytic_plan.md, nen_project_daily_log.md

**Đợt N5:**
nen_document_document.md, nen_project_task.md, nen_hr_work_entry.md, nen_hr_leave.md, nen_employee_document.md, nen_hr_departure_wizard.md, nen_survey_question.md, nen_stock_lot.md

**Đợt N6:**
nen_stock_landed_cost.md, nen_account_payment.md, nen_user_token.md, nen_crm_lead.md, nen_maintenance_equipment.md, nen_mysign_area.md, nen_stock_valuation_adjustment_lines.md, nen_stock_location.md

**Đợt N7 (7 file còn lại):**
nen_stock_quant.md, nen_account_bank_statement.md, nen_account_bank_statement_line.md, nen_basemodel_masterdata_modify_inherit.md, nen_workflow_base.md, nen_survey_category.md, nen_fleet_vehicle.md

Nhóm 37 file "sạch" (xử lý nhanh, 1 đợt lớn hoặc gộp vào cuối mỗi đợt N khi còn dư sức): tất cả file phụ còn lại trong danh sách 84 không thuộc các đợt N1-N7 trên.

## 6. Tiến độ

### 6.1 Nhóm cần đọc kỹ (47 file)
| Đợt | File | Số module mở rộng | Đã rà |
|---|---|---|---|
| N1 | ke_toan_tai_chinh/models/nen_account_move.md | 21 | [x] 8 nút thật (trong 26 module), đã viết bảng "Nút bấm liên quan" |
| N2 | ke_toan_tai_chinh/models/nen_account_report.md | 5 | [x] Không có XML button; có 2 thay đổi control panel (nút Áp dụng JS, nút xuất PDF/XLS dạng dropdown) đã ghi |
| N2 | kho_san_xuat/models/nen_stock_move.md | 5 | [x] Không có nút thật (digest 0 button); chỉ có thay đổi hành vi ngày lùi (backdating), đã ghi chú |
| N2 | kho_san_xuat/models/nen_stock_picking.md | 3 | [x] 5 nút thật (In x2, Create Transfer x2, Reassign Location), đã viết bảng |
| N2 | du_an_thi_cong/models/nen_project_project.md | 3 | [x] 2 nút thật (Xem nhật ký công trường, Import MPP), đã viết bảng |
| N2 | nhan_su_luong/models/nen_hr_employee.md | 3 | [x] 4 nút thống kê thật (HR Document, 3 nút skill report), đã viết bảng |
| N2 | ke_toan_tai_chinh/models/nen_account_move_line.md | 3 | [x] Không có nút thật (digest 0 button), đã sửa câu giới thiệu |
| N2 | nhan_su_luong/models/nen_hr_department.md | 3 | [x] 3 nút thống kê thật (Grades/Ranks/Roles), đã viết bảng |
| N3 | master_data/models/nen_product_category.md | 2 | [x] Không có nút thật (digest 0 button) |
| N3 | he_thong_cntt/models/nen_log_workflow_trans.md | 2 | [x] Không có nút thật trên đúng model này (nút của 2 module này ở model khác) |
| N3 | nhan_su_luong/models/nen_hr_attendance.md | 2 | [x] Không có nút thật (digest 0 button); các trường hợp lệ/muộn/sớm là trường tính, không qua nút |
| N3 | ke_toan_tai_chinh/models/nen_account_account.md | 2 | [x] Không có nút thật (digest 0 button) |
| N3 | ke_toan_tai_chinh/models/nen_account_journal.md | 2 | [x] Không có nút thật (digest 0 button) |
| N3 | du_an_thi_cong/models/nen_construction_ipc.md | 2 | [x] Việc đã thành thừa: một session khác đã viết đè toàn bộ file này thành tài liệu chứng từ đầy đủ (Phiếu giá IPC), đã có sẵn mục nút bấm + công thức chi tiết hơn bản tôi viết. Không cần làm gì thêm |
| N3 | ke_toan_tai_chinh/models/nen_account_chart_template.md | 2 | [x] Không có nút thật (digest 0 button, model cài đặt hệ thống) |
| N3 | master_data/models/nen_administrative_region.md | 1 | [x] Không có nút thật (digest 0 button) |
| N4 | nhan_su_luong/models/nen_planning_sheet.md | 1 | [x] Không có nút thật trên đúng model này |
| N4 | nhan_su_luong/models/nen_survey_survey.md | 1 | [x] Không có nút trên model khảo sát; nút thật (Extend Deadline) + đổi ribbon ở survey.user_input — đã quyết định gộp vào chính file này (mục 3), không lập file riêng |
| N4 | he_thong_cntt/models/nen_external_application.md | 1 | [x] 2 nút thật (Generate Secret, toggle_active), đã viết bảng |
| N4 | hanh_chinh/models/nen_room_booking.md | 1 | [x] Không có nút thật (digest 0 button) |
| N4 | ke_toan_tai_chinh/models/nen_account_analytic_account.md | 1 | [x] Không có nút thật (digest 0 button) |
| N4 | he_thong_cntt/models/nen_push_notification_log_history.md | 1 | [x] Không có nút (model log) |
| N4 | ke_toan_tai_chinh/models/nen_account_analytic_plan.md | 1 | [x] Không có nút thật (digest 0 button) |
| N4 | du_an_thi_cong/models/nen_project_daily_log.md | 1 | [x] Không có nút thật (digest 0 button) |
| N5 | hanh_chinh/models/nen_document_document.md | 1 | [x] 1 nút thật (Regenerate Thumbnail), đã viết |
| N5 | du_an_thi_cong/models/nen_project_task.md | 1 | [x] 2 nút thật (Complete/To Do trên dòng checklist) + công thức % tiến độ, có ví dụ |
| N5 | nhan_su_luong/models/nen_hr_work_entry.md | 1 | [x] Không có nút thật (digest 0 button) |
| N5 | nhan_su_luong/models/nen_hr_leave.md | 1 | [x] Không có nút thật (digest 0 button) |
| N5 | nhan_su_luong/models/nen_employee_document.md | 1 | [x] Không có nút thật (digest 0 button) |
| N5 | nhan_su_luong/models/nen_hr_departure_wizard.md | 1 | [x] Không có nút mới, nhưng đổi hành vi nút gốc Register Departure (gỡ mysign), đã ghi |
| N5 | nhan_su_luong/models/nen_survey_question.md | 1 | [x] 1 nút thật (Save matrix), đã viết |
| N5 | kho_san_xuat/models/nen_stock_lot.md | 1 | [x] Không có nút thật (digest 0 button) |
| N6 | kho_san_xuat/models/nen_stock_landed_cost.md | 1 | [x] Không có nút thật (digest 0 button) |
| N6 | ke_toan_tai_chinh/models/nen_account_payment.md | 1 | [x] 1 nút thật (Generate Number), đã viết |
| N6 | he_thong_cntt/models/nen_user_token.md | 1 | [x] Không có nút thật (digest 0 button) |
| N6 | ban_hang/models/nen_crm_lead.md | 1 | [x] Không có nút thật (digest 0 button) |
| N6 | hanh_chinh/models/nen_maintenance_equipment.md | 1 | [x] 1 nút thống kê thật (Moves), đã viết |
| N6 | hanh_chinh/models/nen_mysign_area.md | 1 | [x] Không có nút thật (digest 0 button) |
| N6 | kho_san_xuat/models/nen_stock_valuation_adjustment_lines.md | 1 | [x] Không có nút thật (digest 0 button); đã dọn đoạn văn bản tiếng Anh sót lại |
| N6 | kho_san_xuat/models/nen_stock_location.md | 1 | [x] Không có nút thật (digest 0 button) |
| N7 | kho_san_xuat/models/nen_stock_quant.md | 1 | [x] Không có nút thật (digest 0 button) |
| N7 | ke_toan_tai_chinh/models/nen_account_bank_statement.md | 1 | [x] Không có nút thật (digest 0 button) |
| N7 | ke_toan_tai_chinh/models/nen_account_bank_statement_line.md | 1 | [x] Không có nút thật trên đúng model (nút import ở wizard riêng) |
| N7 | master_data/models/nen_basemodel_masterdata_modify_inherit.md | 1 | [x] Không có nút thật (digest 0 button) |
| N7 | he_thong_cntt/models/nen_workflow_base.md | 1 | [x] Không có nút thật (digest 0 button; hàm chỉ sinh view động) |
| N7 | nhan_su_luong/models/nen_survey_category.md | 1 | [x] Không có nút thật (digest 0 button) |
| N7 | hanh_chinh/models/nen_fleet_vehicle.md | 1 | [x] 1 nút thật (Bookings), đã viết |

### 6.2 Nhóm "sạch" (37 file, không có module khả năng liên quan nút theo quét thô) — ĐÃ XONG 2026-11-07
Danh sách đúng 37 file (tính lại bằng script, không suy ra bằng phép loại trừ): nen_account_analytic_distribution_model.md, nen_account_report_column.md, nen_account_tax.md, nen_barcode_nomenclature.md, nen_base_import_import.md, nen_company_property.md, nen_discuss_channel.md, nen_hr_applicant_skill.md, nen_hr_expense.md, nen_hr_hospital.md, nen_hr_payslip_run.md, nen_internal_reminder.md, nen_jobtest_package.md, nen_ks_dashboard_ninja_item.md, nen_mailing_list.md, nen_menu_overview.md, nen_merge_record_history.md, nen_partner_field_required.md, nen_product_product.md, nen_product_return_reason.md, nen_product_supplierinfo.md, nen_project_daily_log_dashboard.md, nen_purchase_order_line.md, nen_re_loan_note.md, nen_resource_calendar.md, nen_resource_calendar_leaves.md, nen_room_office.md, nen_room_room.md, nen_sale_order_line.md, nen_sign_group.md, nen_sign_item_role.md, nen_stock_average_cost_price.md, nen_stock_picking_type.md, nen_stock_report_abstract.md, nen_stock_warehouse.md, nen_workflow_role.md, nen_workflow_trans.md.

Đã làm: với mỗi file, xác nhận lại bằng grep trực tiếp trong `xboss-odoo` (không chỉ số liệu quét thô) rằng các module mở rộng liên quan không có `<button` và không có `def action_*`/`def button_*`; cũng kiểm tra kiểu ghi đè trực tiếp (`Class.method = func`) cho toàn bộ 37 module — không có trường hợp nào liên quan đến nút (chỉ có override kỹ thuật như `write`, `_load_records`, `_get_dest_account`...). Đã sửa câu "chưa đọc logic thay đổi"/"theo quy trình viết tài liệu" trong cả 37 file thành câu xác nhận đã kiểm tra, không có nút riêng. Riêng `nen_hr_expense.md` có thêm mục "Các thành phần liên quan" cũng đã sửa.

**Lưu ý đường dẫn (đã xử lý xong):** `models/menus/reports/security` đã được di chuyển từ cấu trúc phẳng sang thư mục con theo phòng ban (`ke_toan_tai_chinh/models/`, `mua_hang/models/`, `ban_hang/models/`, `kho_san_xuat/models/`, `du_an_thi_cong/models/`, `hanh_chinh/models/`, `he_thong_cntt/models/`, `nhan_su_luong/models/`, `master_data/models/`). Toàn bộ đường dẫn `models/nen_*.md` trong kế hoạch này (mục 5, 6.1) đã được cập nhật sang đường dẫn mới theo đúng phòng ban — không cần tra lại.

## 7. Giai đoạn 3 (tuỳ chọn, làm sau khi xong Giai đoạn 1-2)
Rà lại 48 file chứng từ lớn đã có mục nút bấm, đối chiếu lại với source hiện tại (phòng trường hợp module nâng version thêm nút mới mà chưa cập nhật — xem mục 6 của skill, chế độ `sync`). Không nằm trong phạm vi ngay bây giờ; lập đợt riêng nếu cần.

## 8. Kiểm tra trước khi báo xong mỗi đợt
Áp dụng mục 7 của skill `xb-module-docs`, thêm:
- Mọi nút mới bổ sung có nguồn `file:dòng` trong phần tham chiếu kỹ thuật.
- Không viết nút nào mà chưa xác nhận đúng model của file (tránh nút của model khác trong cùng module).
- `provenance.json` cập nhật đúng module đã đóng góp mục "nút"/"công thức".
