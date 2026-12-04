# Hồ sơ kỹ thuật: PHIẾU ĐÁNH GIÁ PHỎNG VẤN

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `4ff3fd870bdadb38206e386c6ce4c710`). Không chép code.

- report_id: `cc1_hcm_recruitment_survey:action_report_recruiment_assess_applicant`; loại: In chứng từ; model/xmlid: `cc1_hcm_recruitment_survey.action_report_recruiment_assess_applicant`
- Tài liệu người dùng: `nhan_su_luong/reports/phieu_danh_gia_phong_van.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_hcm_recruitment_survey` | có | có | cc1/cc1_hcm_recruitment_survey/report/recruiment_assess_applicant_report.xml record cc1_hcm_recruitment_survey.action_report_recruiment_assess_applicant |

## 2. Điểm vào


## 6. File nguồn

- `cc1/cc1_hcm_recruitment_survey/report/recruiment_assess_applicant_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_hcm_recruitment_survey:action_report_recruiment_assess_applicant

- Model: `survey.user_input`; report_type: `controller`; report_name: `default_recruiment_assess_applicant`; output_file: `pdf`
- print_report_name: `'PHIẾU ĐÁNH GIÁ PHỎNG VẤN CỦA %s' % (object.assess_applicant_id.partner_name or '')`
- Lớp action: cc1_hcm_recruitment_survey (cc1/cc1_hcm_recruitment_survey/report/recruiment_assess_applicant_report.xml)
- File mẫu: `cc1/cc1_hcm_recruitment_survey/templates/odt/phieu_danh_gia_phong_van.odt`

## Bảng cột theo vòng lặp

Vòng lặp `line in data['result_list']` (sheet Table3, hàng thân 5)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | YẾU TỐ ĐÁNH GIÁ | `line[1] or ''` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Table2/1/3 | `data._object_.assess_applicant_id.partner_name or ''` |
| Table2/1/6 | `data._object_.assess_applicant_id.job_id.name or ''` |
| Table2/2/3 | `data._object_.assess_applicant_id.department_id.name or ''` |
| Table2/2/6 | `data._tools_.format_date(data._object_.create_date or '')` |
| Table2/3/3 | `data._object_.partner_id.name or ''` |
| Table2/3/6 | `data._object_.partner_id.employee_ids and data._object_.partner_id.employee_ids[0].job_id.name or ''` |
| Table3/5/1 | `line[1] or ''` |
| Table3/8/1 | `line[1] or ''` |
| Table3/8/2 | `line[2] or ''` |
| Table3/8/3 | `line[3] or ''` |
| Table3/8/5 | `line[4] or ''` |
| Table3/8/7 | `line[5] or ''` |
| Table3/8/9 | `line[6] or ''` |
| Table3/8/11 | `line[7] or ''` |
| Table4/1/1 | `data['other_comment_response_data'] or ''` |
| Table4/17/2 | `data['reason_reject_response_data'] or ''` |
| Table4/20/1 | `data._object_.partner_id.name or '' ; data._tools_.format_date(data._object_.create_date or '')` |

## Nhãn tĩnh

PHIẾU ĐÁNH GIÁ PHỎNG VẤN, Số hiệu: CC1-HR-01.F5Ngày hiệu lực:Lần ban hành: 02, Tên ứng viên, :, Vị trí dự tuyển, :, Bộ phận, :, Ngày phỏng vấn, :, Tên người phỏng vấn, :, Chức vụ, :, YẾU TỐ ĐÁNH GIÁ, Đánh giá bằng cách ghi số điểm (thang 100) hoặc khoanh tròn N/A, NHẬN XÉT(Vui lòng ghi chi tiết để tiện tham chiếu), 1:Kém(1), 2:Dưới TB(2), 3:Trung bình (3), 4:Tốt(4), 5:Rất tốt(5), N/AKhông đánh giá, KẾT LUẬN, xĐạt, Tuyển dụng, Không đạtLý do:………………………………………………………………, Chuyển vị trí khác, Xem xét sau, Đạt, Tuyển dụng, Không đạtLý do:………………………………………………………………, xChuyển vị trí khác, Xem xét sau, Đạt, Tuyển dụng, Không đạtLý do:………………………………………………………………, Chuyển vị trí khác, xXem xét sau, Đạt, Tuyển dụng, Chuyển vị trí khác, Xem xét sau

## Điều kiện (if)
- `line[0]`
- `not line[0]`
- `data['conclusion_data'][0]`
- `data['conclusion_data'][1]`
- `data['conclusion_data'][2]`
- `data['conclusion_data'][3]`

## custom_report()
- cc1_hcm_recruitment_survey `cc1/cc1_hcm_recruitment_survey/models/survey_input.py:128` (survey.user_input) nhánh=không; khớp báo cáo này=False; khóa=[]
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: ['other_comment_response_data', 'reason_reject_response_data', 'result_list']; chưa thấy nơi đặt: ['other_comment_response_data', 'reason_reject_response_data', 'result_list']

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 0
- Không thấy trường thiếu.
