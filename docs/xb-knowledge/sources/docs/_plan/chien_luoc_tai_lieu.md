# Chiến lược viết tài liệu tối ưu token

Cập nhật: 2026-11-07. Hàng đợi máy đọc: `work_queue.json` (39 module hạng A còn lại, xếp theo số model mới).

## 1. Đơn vị viết là model hoặc chứng từ, không phải module
- Một chứng từ có thể được nhiều module mở rộng. Viết một file cho model đó, gộp mọi module vào file. Không viết một file mỗi module.
- Ví dụ: `hr.discipline` được 2 module đụng tới (kỷ luật và quyết định nhân sự). Chỉ một file `nhan_su_luong/models/hr_discipline.md`.
- Đơn vị viết = model có quy trình hoặc nghiệp vụ (hạng A). Model phụ (dòng chi tiết, cấu hình, wizard) gom vào chứng từ cha.

## 2. Phân loại đầu vào để không đọc thừa
| Loại | Nguồn | Xử lý | Token |
|---|---|---|---|
| Module hạng A có model nghiệp vụ | `work_queue.json` | Viết file theo model | Cao: trích bằng `digest.py`, đọc có chọn lọc |
| Module hạng B chỉ mở rộng (108 module) | `rest_extract.json` | Không viết file riêng. Ghi module vào mục "Các thành phần liên quan" của model cha | Thấp: không đọc mã, chỉ tra tên model cha |
| Module hạng B có model mới (71 module) | `rest_extract.json` | Gom vào model cha nếu có, không thì ghi provenance | Trung bình |
| Hạng C và X | `modules.json` | Chỉ ghi registry. Module không có mã nguồn bị bỏ qua theo yêu cầu | Gần 0 |
| Module Odoo gốc (201 module có mã trong Odoo 17 community) | `inventory.json` | Sinh tài liệu tham chiếu bằng script (`render_ref.py`), không viết văn xuôi | Thấp: không có bước đọc tay |

Các model "nhiễu" bị loại khỏi hàng đợi: `res.company`, `res.users`, `res.partner`, `ir.attachment`, `name`, `code`, `employee_id`, `report.*`, `ir.*`. Đây là model kế thừa hoặc mã kỹ thuật, không phải chứng từ nghiệp vụ. Chúng chỉ được ghi vào provenance.

## 3. Quy tắc đọc mã (đây là phần tốn token nhất)
1. Chạy `digest.py` một lần cho cả cụm, đặt `DIGEST_MODULES` gồm mọi module định nghĩa hoặc mở rộng model. Kết quả là JSON gọn.
2. Không `cat` toàn bộ file model. Dùng `grep -n "def \|state\|raise\|_sql_constraints\|api.constrains"` để lấy vị trí logic, rồi đọc đúng khoảng dòng đó.
3. Đọc toàn bộ file chỉ khi model có logic trạng thái phức tạp và file dưới ~300 dòng. Lần này đã dùng cách đó cho `hr_reclassify_employee.py` (280 dòng) và `recruitment_request.py` (316 dòng).
4. Nhãn tiếng Việt: chạy `po_labels.py` một lần cho cả cụm, lưu JSON, không gọi lại.
5. Viết file một lần. Sửa bằng Edit thay vì viết lại toàn bộ file.
6. Kiểm tra cuối (mục 7 của skill) bằng grep, không đọc lại file.

## 4. Thứ tự làm (ưu tiên giá trị nghiệp vụ, gom theo cụm)
Cụm 1, nhân sự (đang làm dở): `xb_hr_reclassify` (đã đọc đủ, còn viết), `xb_hr_recruitment_request` (đã đọc đủ), `xb_hr_contest`, `xb_hr_overtime`, `xb_hr_manual_attendance` + `_planning`, `xb_hr_contract`, `xb_hr_employee_advance`, `xb_hr_appraisal`, `xb_hr_leave_accrual_plan` (cả hai bản), `xb_hr_payroll` (37 model, tách thành nhiều file, làm sau cùng trong nhóm này).
Cụm 2, còn lại theo thứ tự `work_queue.json`: approvals (`xb_approvals`, `xb_approval_document`, `xb_approvals_configuration`), workflow, document, project audit, planning, helpdesk, attendance device, knowledge, appointment, business trip, equipment allocation, material requisition.

Mỗi lượt làm 3–4 unit, rồi báo tiến độ trong `ke_hoach_tai_lieu.md`.

## 5. Sản phẩm phụ dùng chung (làm một lần, dùng cho cả cụm)
- `inventory.json` (module → nguồn, phiên bản): đã có trong scratchpad.
- `modules.json`: trạng thái từng module (`pending`, `pending_native`, `pending_unplanned`, `documented`, `skipped_no_source`).
- Mẫu mục "Tham chiếu kỹ thuật" do `render_ref.py` sinh, không viết tay.

## 6. Những việc không làm để tiết kiệm token
- Không đọc view XML toàn bộ. Chỉ grep nút (`button name=`) và `invisible`. Digest đã có sẵn danh sách nút.
- Không đọc `static/`, `i18n/` ngoài file `.po` đã trích, `tests/`.
- Không viết lại tài liệu đã xong trừ khi `models_md5` đổi.
- Không mở rộng sang module "nhiễu" ở mục 2.

## 7. Quyết định cần bạn xác nhận
1. Module Odoo gốc chỉ có tài liệu tham chiếu tự sinh, không có văn xuôi. Đồng ý không?
2. Hạng C và X bị bỏ qua hoàn toàn, chỉ ghi registry. Đồng ý không?
