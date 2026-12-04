# Kế hoạch chạy tiếp viết tài liệu (dùng cho phiên mới)

> **Lưu ý (2026-11-07, đợt 5):** các số liệu trong file này đã lỗi thời. Số liệu hiện tại theo `_registry/modules.json` nằm ở mục "Tiến độ cập nhật (2026-11-07, đợt 5)" của `ke_hoach_tai_lieu.md`. Hàng đợi hạng A đã hết, không còn module A pending.


Cập nhật: 2026-11-07. File này tự đủ để tiếp tục mà không cần ngữ cảnh hội thoại cũ.

## 1. Trạng thái hiện tại (đọc từ `_registry/modules.json`)
| Trạng thái | Hạng | Số module | Xử lý |
|---|---|---|---|
| documented | A | 14 | Đã viết xong |
| documented_in_parent | A | 1 | Gom vào tài liệu cha |
| partial | A | 19 | Đã viết một phần từ đợt trước. Rà soát trước khi bổ sung (mục 4) |
| pending | A | 33 | Chưa viết. Hàng đợi trong `work_queue.json`, còn 32 module sau khi trừ các module đã xong |
| partial | B | 2 | Rà soát cùng cụm với tài liệu cha |
| pending | B | 349 | Gom vào tài liệu cha, không viết file riêng (mục 3) |
| pending | C | 118 | Chỉ ghi registry. Không viết |
| pending | None | 3 | Kiểm tra lại phân hạng |
| deferred_native | NATIVE | 201 | Bỏ qua ở lượt này. Chưa có tài liệu (mục 5) |
| pending_unplanned | UNPLANNED | 87 | Đưa vào kế hoạch viết, phân loại trước khi viết (mục 6) |
| skipped_no_source | X | 152 | Bỏ qua theo yêu cầu |

Tổng 981 dòng registry. Tài liệu đã có trong `models/`: discipline, award, welfare_insurance, reclassify_employee, recruitment_request, overtime_plan, manual_attendance, hr_contract, hr_contest, employee_resignation, loan và các tài liệu tài chính đợt đầu.

## 2. Vòng lặp làm việc cho mỗi module hạng A
Lệnh xem việc kế tiếp: `python3 _plan/tools/next_units.py 4`

Cho mỗi unit (một chứng từ hoặc model), theo đúng thứ tự:
1. **Trích dữ kiện một lần:** `DIGEST_MODULES=<các module định nghĩa hoặc mở rộng model> DIGEST_OUT=<scratchpad>/digest python3 _plan/tools/digest.py <model...>`. Lấy trường, trạng thái, nút, hàm, quyền.
2. **Nhãn Việt một lần:** `python3 _plan/tools/po_labels.py <tất cả module của cụm>`, lưu JSON vào scratchpad.
3. **Đọc logic có chọn lọc:** `grep -n "def \|raise \|state\|api.constrains\|_sql_constraints"` trên file model. Chỉ đọc đúng khoảng dòng có logic. Không `cat` file lớn (trên 300 dòng). Với file rất lớn (trên 800 dòng), chỉ dựa vào digest và grep.
4. **Viết file một lần** theo cấu trúc skill mục 4 (tầng người dùng trước, tham chiếu kỹ thuật cuối). Không có tên module trong thân tài liệu. Không có dấu gạch dài. Tiêu đề dùng `##`/`###`.
5. **Đánh dấu:** `python3 _plan/tools/mark_done.py <tech> models/<file>.md <model1,model2> <đường_dẫn_source>`. Script tự cập nhật registry, provenance và modules.md.
6. **Kiểm tra bằng grep** (không đọc lại file): tên module trong thân, `—`, `**` ngoài bảng, thuật ngữ kỹ thuật ngoài phần tham chiếu.

Mỗi lượt làm 3–4 unit, rồi dừng và báo tiến độ ngắn.

## 3. Module hạng B (349 cái): gom, không viết riêng
- Với mỗi module B, tra model cha: model nó `_inherit` (trong `_plan/rest_extract.json` hoặc `inventory.json`).
- Nếu model cha đã có tài liệu, thêm một dòng vào mục "Các thành phần liên quan" của tài liệu đó: tên hiển thị, nội dung thay đổi một câu. Đây là phần việc rẻ nhất, không cần đọc mã.
- Nếu model cha chưa có tài liệu, ghi provenance rồi chờ đến khi model cha được viết.
- Module B không có model cha: ghi `pending_parent` trong provenance.

## 4. Rà soát 19 module hạng A `partial`
Đây là các module đợt đầu viết một phần (ví dụ tài sản, thanh toán, bù trừ, đối ứng). Với mỗi module:
1. Đối chiếu `docs` trong registry với nội dung thực tế của tài liệu.
2. Nếu thiếu mục bắt buộc của skill (mục 4 gồm 13 phần), bổ sung phần thiếu.
3. Nếu đủ, chuyển sang `documented` bằng `mark_done.py`.

## 5. Module Odoo gốc (201 cái): bỏ qua ở lượt này
- Trạng thái `deferred_native`. Không viết tài liệu tham chiếu và không xử lý trong các phiên tới, trừ khi người dùng yêu cầu lại.
- Mã nguồn Odoo 17.0 community đã tải về scratchpad chỉ để đối chiếu. Không cần tải lại.

## 6. Module ngoài kế hoạch (87 cái): đưa vào kế hoạch, phân loại sau
- Trạng thái `pending_unplanned`. Các module này thuộc phạm vi viết tài liệu, nhưng chưa có hạng A/B/C.
- Bước phân loại (làm trước khi viết từng module): trích model mới và model kế thừa bằng `batch_extract.py` (sửa để nhận danh sách module thay vì batch), rồi phân hạng theo quy tắc mục 4c của skill:
  - A: có model nghiệp vụ mới có trường trạng thái hoặc nút nghiệp vụ.
  - B: chỉ mở rộng model khác, không có trạng thái riêng.
  - C: giao diện, công cụ, hotfix không có model nghiệp vụ.
- Kết quả phân loại ghi vào `modules.json` (trường `tier`). Đề xuất A/B/C này cần BA xác nhận trước khi viết hạng A.
- Hạng A sau phân loại được nối vào `work_queue.json` và đi theo đúng vòng lặp mục 2.
- Hạng B và C của nhóm này xử lý như mục 3 và mục 1.

## 7. Hạn mức token cho mỗi phiên
- Một phiên làm 3–4 unit hạng A, cộng gom hạng B theo lô (ví dụ 30–50 dòng mỗi lần), cộng rà soát tối đa 5 module partial.
- Không đọc lại tài liệu đã xong trừ khi `models_md5` đổi.
- Không dùng sub-agent trừ khi người dùng yêu cầu rõ.
- Lưu nhãn Việt và digest vào scratchpad để dùng lại, không gọi lại công cụ cho cùng một model.

## 8. Quyết định còn mở (cần người dùng trả lời)
1. Đã quyết định: module Odoo gốc bỏ qua ở lượt này.
2. Hạng C và X chỉ ghi registry (chưa thay đổi quyết định này).
3. Đã quyết định: 87 module ngoài kế hoạch đưa vào kế hoạch viết, phân loại sau. Module Odoo gốc bỏ qua ở lượt này.

## 9. Điều kiện dừng
- Hết hàng đợi A (`next_units.py` báo 0), rà soát xong 19 partial, gom xong B có model cha đã viết.
- Module Odoo gốc đã được bỏ qua theo quyết định (không thuộc điều kiện dừng).
- Registry không còn trạng thái `pending` nào ngoài C, X, `deferred_native`, và module ngoài kế hoạch đã phân loại (mục 6).

## 10. Lời nhắc cho phiên mới
Dán nguyên văn đoạn sau vào phiên mới:

> Đọc `XB-KNOWLEDGE/docs/_plan/ke_hoach_chay_tiep.md` và làm theo. Bắt đầu bằng `python3 XB-KNOWLEDGE/docs/_plan/tools/next_units.py 4`. Áp dụng skill `xb-module-docs`. Làm 3–4 unit rồi báo tiến độ ngắn. Dùng `mark_done.py` sau mỗi unit.

## 11. Quy tắc bổ sung (rút ra từ các đợt gần đây)
1. **Nhãn trường và trạng thái lấy từ bản dịch trước khi viết.** Chạy `po_labels.py` rồi dùng đúng nhãn đó. Không tự đặt nhãn tiếng Việt cho trường (đã gặp lỗi: "Cần truy cập" thay cho "Cấp quyền truy cập"). Nhãn nút không có trong bản dịch thì ghi là chưa đối chiếu.
2. **Không viết câu về hành vi chưa đọc trong mã.** Nếu chưa tìm thấy nơi gọi hàm (grep trả rỗng), ghi "chưa tìm thấy nơi gọi" thay vì mô tả luồng.
3. **Module lớn (trên 1.500 dòng):** chỉ dùng `digest.py`, `grep` theo `raise`, `def action_`, `state =`, và đọc tối đa 3 đoạn 20–30 dòng.
4. **Module nhỏ phụ thuộc module đã có tài liệu:** ghi vào tài liệu cha (`documented_in_parent`), không tạo file mới.
5. **Sau khi viết:** rà soát nhanh các câu mô tả hành vi và nhãn, sửa ngay nếu có câu chưa kiểm chứng, rồi đánh dấu bằng `mark_done.py`.

## 12. Nhật ký phiên 2026-11-07 (kết quả và việc còn lại)
**Đã hoàn thành trong phiên:**
- Hàng đợi hạng A (13 module) đã xong: xb_hr_payroll (4 file), xb_material_requisition, xb_appointment, xb_document_storage, cc1_pa (kpi_result + mục mở rộng trong hr_appraisal), cc1_hr_work_entry, cc1_hcm_recruitment, xb_hr_leave_accrual_plan, bryntum_gantt, cc1_project, xb_stock_costprice.
- Module hạng A ngoài hàng đợi đã xong: xb_stock_costprice (compute_cost_price.md).
- Module phụ gom vào tài liệu cha: cc1_hr_leave_accrual_plan (vào leave_accrual_plan.md), xb_mpr_employee_advance (vào employee_advance.md và job_costing.md).
- Trạng thái cc1_approval: partial (đã gom vào workflow_config.md và expense_request.md, phần mở rộng kế toán chưa đối chiếu).
- README.md đã sinh lại mục lục theo lĩnh vực từ metadata của từng file.

**Còn lại (theo thứ tự ưu tiên):**
1. Rà soát 20 module hạng A partial (mục 4). Kiểm tra bằng script: nhiều file cũ thiếu mục 12 (Báo cáo) hoặc 13 (Cần BA). Cấu trúc các file mới dùng: 12 Báo cáo, 13 Câu hỏi thường gặp, 14 Cần BA. Nên thống nhất về một cấu trúc trước khi sửa hàng loạt.
2. Gom 349 module hạng B vào tài liệu cha (mục 3). Cần đọc thay đổi của từng module, không chỉ tên model.
3. Phân loại 87 module ngoài kế hoạch (mục 6). Nhóm lớn là addon cộng đồng hoặc bên thứ ba (dashboard, queue, audit log, theme, widget). Nhóm nghiệp vụ đáng chú ý: sale_blanket_order, oi_risk_management, construction_contracting_change_order, job_staffing_plan_manpower, odoo_project_phases, odoo_customer_progress_billing, subcontractor_* và job_order_*. Đề xuất hạng A/B/C cần BA xác nhận.
4. Bổ sung thuật ngữ mới vào `_registry/glossary.md` (Đăng ký văn phòng phẩm, WBS, Phiếu công, Bảng công, Kỳ giá vốn, Ứng viên, v.v.). Chưa làm trong phiên này.
5. Module Odoo gốc (201) và hạng C/X: giữ nguyên quyết định của mục 5 và mục 8.

**Ghi chú về lỗi phát hiện trong mã (đã đưa vào mục "Cần BA xác nhận" của từng file):** hàm tạo nhân viên từ ứng viên ghi tham số hệ thống bằng lệnh ghi (hr_applicant); cờ "đã nhận hoàn toàn" của dòng đăng ký văn phòng phẩm không bao giờ được bật; kỳ giá vốn chỉ đổi trạng thái (xem compute_cost_price); route dữ liệu Gantt có CORS "*" (project_gantt).

**Cập nhật cuối phiên (cùng ngày):**
- Hàng đợi hạng A đã hết (`next_units.py` báo 0). cc1_approval chuyển sang `documented`: thêm mục 5a (bút toán giữ lại và thu hồi) vào expense_request.md, thêm câu hỏi 5 vào Cần BA xác nhận, sửa tham chiếu kỹ thuật.
- Chưa làm: rà soát 19 module partial (mục 4), gom 349 module B (mục 3), phân loại 87 module ngoài kế hoạch (mục 6), bổ sung glossary (mục 12.4).
- Khi rà soát partial: phần lớn file partial chỉ có 11 mục, thiếu mục 12 (Báo cáo) và 13 (Câu hỏi). Chạy lại audit trước khi sửa. Cần đọc báo cáo và view của từng module trước khi thêm; không điền khung trống.
