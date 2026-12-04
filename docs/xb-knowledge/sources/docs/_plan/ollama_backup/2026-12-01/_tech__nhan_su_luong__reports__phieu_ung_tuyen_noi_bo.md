# Hồ sơ kỹ thuật: Phiếu ứng tuyển nội bộ

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `e7d8153bceef6dbfc5c302372069e1fe`). Không chép code.

- report_id: `cc1_hcm_recruitment:action_print_phieu_ung_tuyen_noi_bo`; loại: In chứng từ; model/xmlid: `cc1_hcm_recruitment.action_print_phieu_ung_tuyen_noi_bo`
- Tài liệu người dùng: `nhan_su_luong/reports/phieu_ung_tuyen_noi_bo.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_hcm_recruitment` | có | có | cc1/cc1_hcm_recruitment/data/ir_actions_report.xml record cc1_hcm_recruitment.action_print_phieu_ung_tuyen_noi_bo |

## 2. Điểm vào


## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `cc1/cc1_hcm_recruitment/data/ir_actions_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_hcm_recruitment:action_print_phieu_ung_tuyen_noi_bo

- Model: `hr.applicant`; report_type: `controller`; report_name: `phieu_ung_tuyen_noi_bo`; output_file: `pdf`
- print_report_name: `'[%s] Phiếu ứng tuyển nội bộ' % (object.partner_name or 'N/A')`
- Lớp action: cc1_hcm_recruitment (cc1/cc1_hcm_recruitment/data/ir_actions_report.xml)
- File mẫu: `cc1/cc1_hcm_recruitment/templates/odt/004_CC1_PHIEU_UNG_TUYEN_NOI_BO.odt`

## Bảng cột theo vòng lặp

Vòng lặp `line in data._object_.resume_line_experience_ids` (sheet Table2, hàng thân 4)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Công việc | `line.name or ''` |
| 2 | Nơi làm việc | `line.description or ''` |
| 3 | Từ ngày | `line.date_start and data._tools_.format_date(line.date_start) or ''` |
| 4 | Đến ngày | `line.date_end and data._tools_.format_date(line.date_end) or ''` |

Vòng lặp `line in data._object_.resume_line_education_ids` (sheet Table5, hàng thân 4)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Bằng cấp | `line.description or ''` |
| 2 | Chuyên ngành | `line.major_id and line.major_id.name or ''` |
| 3 | Tên trường/Đơn vị Đào tạo | `line.name or ''` |
| 4 | Thời gian | `line.date_start and data._tools_.format_date(line.date_start) or ''` |

Vòng lặp `line in data._object_.resume_line_certificate_ids` (sheet Table5, hàng thân 12)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | CÁC KHÓA ĐÀO TẠO ĐÃ THAM GIA | `line.name or ''` |
| 2 | Năm đào tạo | `line.date_start and line.date_start.strftime('%Y') or ''` |
| 3 | Đơn vị Đào tạo | `line.description or ''` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Table3/1/2 | `data._object_.job_id.name or ''` |
| Table3/2/2 | `data._object_.emp_id.name or ''` |
| Table3/2/4 | `data._object_.emp_id and data._object_.emp_id.code or ''` |
| Table3/3/2 | `data._object_.emp_id and data._object_.emp_id.job_id and data._object_.emp_id.job_id.name or ''` |
| Table3/3/4 | `data._object_.partner_mobile or ''` |
| Table3/4/2 | `data._object_.emp_id and data._object_.emp_id.first_contract_date and data._tools_.format_date(data._object_.emp_id.first_contract_date) or ''` |
| Table3/4/4 | `data._object_.emp_id and data._object_.emp_id.department_id and data._object_.emp_id.department_id.name or ''` |
| Table2/1/1 | `(data.company.partner_id.sudo().short_code or data.company.name or 'N/A').upper()` |
| Table2/4/1 | `line.name or ''` |
| Table2/4/2 | `line.description or ''` |
| Table2/4/3 | `line.date_start and data._tools_.format_date(line.date_start) or ''` |
| Table2/4/4 | `line.date_end and data._tools_.format_date(line.date_end) or ''` |
| Table5/4/1 | `line.description or ''` |
| Table5/4/2 | `line.major_id and line.major_id.name or ''` |
| Table5/4/3 | `line.name or ''` |
| Table5/4/4 | `line.date_start and data._tools_.format_date(line.date_start) or ''` |
| Table5/12/1 | `line.name or ''` |
| Table5/12/2 | `line.date_start and line.date_start.strftime('%Y') or ''` |
| Table5/12/3 | `line.description or ''` |
| Table6/2/1 | `data._object_.cc1_driving_force or ''` |
| Table6/4/1 | `data._object_.strengths or '' ; data._object_.weakness or ''` |
| Table8/1/4 | `data.hr_department_legal_name_short or 'N/A'` |
| Table8/2/1 | `data._object_.create_date.strftime('%d/%m/%Y')` |
| Table8/2/2 | `data._object_.get_workflow_signing_data('QLTT').get('date', '') or ''` |
| Table8/2/3 | `data._object_.get_workflow_signing_data('TPB').get('date', '') or ''` |
| Table8/2/4 | `data._object_.get_workflow_signing_data('PHCNS').get('date', '') or ''` |
| Table8/3/1 | `data._object_.emp_id.name or ''` |
| Table8/3/2 | `data._object_.get_workflow_signing_data('QLTT').get('status', '') or '' ; data._object_.get_workflow_signing_data('QLTT').get('user', '') or ''` |
| Table8/3/3 | `data._object_.get_workflow_signing_data('TPB').get('status', '') or '' ; data._object_.get_workflow_signing_data('TPB').get('user', '') or ''` |
| Table8/3/4 | `data._object_.get_workflow_signing_data('PHCNS').get('status', '') or '' ; data._object_.get_workflow_signing_data('PHCNS').get('user', '') or ''` |

## Nhãn tĩnh

Thăng chức, , Thuyên chuyển, , Khác, , Thăng chức, , Thuyên chuyển, , Khác, , Thăng chức, , Thuyên chuyển, , Khác, , Vị trí ứng tuyển, Họ và Tên:, Mã số nhân viên:, Chức danh hiện tại:, Số điện thoại:, Ngày gia nhập:, Phòng/Ban:, Công việc, Nơi làm việc, Từ ngày, Đến ngày, TRÌNH ĐỘ CHUYÊN MÔN, Bằng cấp, Chuyên ngành, Tên trường/Đơn vị Đào tạo, Thời gian, CÁC KHÓA ĐÀO TẠO ĐÃ THAM GIA, Năm đào tạo, Đơn vị Đào tạo, Điều gì thúc đẩy Anh/Chị ứng cử vào vị trí này?, Hãy liệt kê những điểm mạnh và điểm yếu của Anh/Chị khi ứng cử vào vị trí này?, Ý kiến nhận xét của Trưởng phòng/Ban về nhân viên ứng tuyển, 1. Kết quả công việc, 2. Kiến thức & kinh nghiệm chuyên môn, 3. Kỹ năng Quản trị/ Quản lý, 4. Thái độ, Hành vi, 5. Gắn kết đội ngũ, 6. Phối hợp công việc giữa các Bộ phận/Phòng/Ban, 7. Mức độ tiềm năng, Xác nhận của Nhân viên, Phê duyệt bởiQuản lý trực tiếp, Phê duyệt bởiTrưởng Phòng/Ban

## Điều kiện (if)
- `data._object_.status_change == 'promotion'`
- `data._object_.status_change == 'transfer'`
- `data._object_.status_change == 'salary_adjustment'`
- `not data._object_.resume_line_experience_ids`
- `not data._object_.resume_line_education_ids`
- `not data._object_.resume_line_certificate_ids`

## custom_report()
- cc1_hcm_recruitment `cc1/cc1_hcm_recruitment/models/hr_applicant.py:1211` (hr.applicant) nhánh=['cc1_thay_doi_tinh_trang_nhan_su', 'cc1_thu_moi_nhan_viec']; khớp báo cáo này=False; khóa=['company', 'company_contact', 'contract', 'hr_department_legal_name', 'hr_department_legal_name_short', 'management_info', 'probation', 'probation_info', 'salary_bracket', 'salary_gap']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 0
- Không thấy trường thiếu.
