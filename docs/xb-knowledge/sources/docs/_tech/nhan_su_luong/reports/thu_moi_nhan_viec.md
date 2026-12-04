# Hồ sơ kỹ thuật: Thư mời nhận việc

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `e7d8153bceef6dbfc5c302372069e1fe`). Không chép code.

- report_id: `cc1_hcm_recruitment:action_print_cc1_thu_moi_nhan_viec`; loại: In chứng từ; model/xmlid: `cc1_hcm_recruitment.action_print_cc1_thu_moi_nhan_viec`
- Tài liệu người dùng: `nhan_su_luong/reports/thu_moi_nhan_viec.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_hcm_recruitment` | có | có | cc1/cc1_hcm_recruitment/data/ir_actions_report.xml record cc1_hcm_recruitment.action_print_cc1_thu_moi_nhan_viec |

## 2. Điểm vào


## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `cc1/cc1_hcm_recruitment/data/ir_actions_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_hcm_recruitment:action_print_cc1_thu_moi_nhan_viec

- Model: `hr.applicant`; report_type: `controller`; report_name: `cc1_thu_moi_nhan_viec`; output_file: `pdf`
- print_report_name: `'[%s] Thư mời nhận việc' % (object.partner_name or 'N/A')`
- Lớp action: cc1_hcm_recruitment (cc1/cc1_hcm_recruitment/data/ir_actions_report.xml)
- File mẫu: `cc1/cc1_hcm_recruitment/templates/odt/007_CC1_THU_MOI_NHAN_VIEC.odt`

## Bảng cột theo vòng lặp

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Bảng2/1/3 | `data._object_.job_id.name or ''` |
| Bảng2/1/4 | `data._object_.level_id.sudo().name or ''` |
| Bảng2/2/3 | `data._object_.department_id.name or ''` |
| Bảng2/3/3 | `data.management_info.get('job_title', '')` |
| Bảng2/4/3 | `data.probation_info.get('number_of_days', '--') ; data.probation_info.get('start_date_formatted', '--/--/----') ; data.probation_info.get('end_date_formatted', '--/--/----')` |
| Bảng2/5/3 | `data.probation_info.get('probation_salary_formatted', '0,00')[:-3]` |
| Bảng2/6/3 | `data._tools_.formatLang(data._object_._get_advatage_amount_by_contract_type('HTNO', 'probation'))[:-3]` |
| Bảng2/8/3 | `data.probation_info.get('official_salary_formatted', '0,00')[:-3]` |
| Bảng2/9/3 | `data._tools_.formatLang(data._object_._get_advatage_amount_by_contract_type('HTNO'))[:-3]` |
| Bảng2/12/3 | `data._tools_.formatLang(data._object_._get_advatage_amount_by_contract_type('HSNL'))[:-3]` |
| Bảng2/17/3 | `data._object_.work_location_id.sudo().name or ''` |
| Bảng2/21/3 | `data._object_.get_applicant_gender()` |
| Bảng2/23/3 | `data._object_.get_applicant_gender()` |
| Bảng2/24/3 | `data._object_.get_applicant_gender()` |
| Bảng2/26/3 | `data._object_.get_applicant_gender() ; data.company_contact.short_code or 'Công ty'` |
| Bảng2/27/3 | `data._object_.get_applicant_gender()` |
| Bảng2/28/3 | `data._object_.get_applicant_gender() ; data.company.name or 'N/A' ; data._object_.get_applicant_gender() ; data.hr_department_legal_name ; data._object_.get_applicant_gender() ; data.company.name or 'N/A' ; data._object_.get_applicant_gender()` |
| Bảng2/29/3 | `data._object_.get_applicant_gender() ; data._object_.get_applicant_gender() ; data._object_.get_applicant_gender() ; data._object_.get_applicant_gender()` |
| Bảng2/30/3 | `data._object_.get_applicant_gender() ; data._object_.get_applicant_gender()` |
| Bảng3/2/1 | `data.company.hr_department_id.sudo().manager_id.name or '…………………………………………..' ; data.company.hr_department_id.sudo().manager_id.job_id.name or '…………………………………………..'` |
| p/2/0 | `data._object_.get_applicant_gender() ; data._object_.partner_name or 'Ứng viên'` |
| p/4/0 | `data._object_.get_applicant_gender() ; data._object_.partner_name or 'Ứng viên'` |
| p/5/0 | `data._object_.get_applicant_gender() ; data._object_.job_id.name or 'N/A' ; data.company.name or 'N/A' ; data._object_.get_applicant_gender()` |
| p/6/0 | `data._object_.get_applicant_gender() ; data.company_contact.short_code or 'Công ty' ; data._object_.get_applicant_gender()` |
| p/7/0 | `data.hr_department_legal_name` |

## Nhãn tĩnh

1., Chức danh, 2., Phòng ban làm việc, 3., Báo cáo trực tiếp cho, 4., Thời gian thử việc, 5., Mức lương thử việc, 6., Trợ cấp nhà ở, Phụ cấp Công trường, Theo chính sách Công ty, 7., Mức lương chính thức, 8., Trợ cấp nhà ở, Trợ cấp đi cấp Công trường, Theo chính sách công ty, 9., Các khoản trợ cấp:, Trợ cấp hồ sơ năng lực, Trợ cấp điện thoại, Theo chính sách công ty, Trợ cấp đi lại (nếu có), Theo chính sách công ty, Tiền ăn giữa ca, Theo chính sách công ty, 10., Hình thức trả lương, Chuyển khoản một (01) lần vào tài khoản cá nhân, chậm nhất vào ngày 7 (bảy) của tháng liền kề., 11., Địa điểm làm việc, 12., Thời gian làm việc, 48 giờ/tuần. Từ 8:00 giờ đến 17:00 giờ (Thứ Hai - Thứ Bảy).Thời gian nghỉ trưa: 12:00 giờ - 13:00 giờ., 13., Nội dung công việc, Theo bản mô tả công việc và theo chức danh đề cập tại Điều 1., 14., Lương tháng 13, Áp dụng theo chính sách hiện hành của Công ty., 15., Thưởng theo thành tích, 16., Bảo hiểm sức khỏe/Bảo hiểm tai nạn, Áp dụng theo Chính sách hiện hành của Công ty., 17., Nghĩa vụ đối với BHXH, BHYT, BHTN, 18., Thuế Thu nhập cá nhân, 19., Phép năm, 15 ngày phép/năm (tương đương 1.25 ngày phép/tháng). Số ngày phép thực hưởng sẽ được tính theo tỉ lệ số tháng làm việc trong trường hợp công tác ít hơn một năm. Việc sử dụng ngày nghỉ phép sẽ tuân theo chính sách chung và Nội quy lao động của Công ty.Không áp dụng phép năm trong thời gian thử việc., 20., Thuyên chuyển, 21., Giao ước về Bảo mật, 22., Xung đột về Quyền lợi, 23., Kiểm tra sức khỏe tuyển dụng và nhân thân, 24., Các thoả thuận khác, Chữ ký nhân viên, _______________________________, Họ tên, _______________________________, Ngày ký, _______________________________, Thư riêng tư, yêu cầu bảo mật thông tin, THƯ MỜI NHẬN VIỆC, Trân trọng,, Tôi hiểu và đồng ý hoàn toàn với các điều khoản và điều kiện ghi trong Thư Mời Nhận việc này.

## Điều kiện (if)

## custom_report()
- cc1_hcm_recruitment `cc1/cc1_hcm_recruitment/models/hr_applicant.py:1211` (hr.applicant) nhánh=['cc1_thay_doi_tinh_trang_nhan_su', 'cc1_thu_moi_nhan_viec']; khớp báo cáo này=True; khóa=['company', 'company_contact', 'contract', 'hr_department_legal_name', 'hr_department_legal_name_short', 'management_info', 'probation', 'probation_info', 'salary_bracket', 'salary_gap']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 0
- Không thấy trường thiếu.
