# Hồ sơ kỹ thuật: Yêu cầu tuyển dụng

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `e7d8153bceef6dbfc5c302372069e1fe`). Không chép code.

- report_id: `cc1_hcm_recruitment:action_print_yeu_cau_tuyen_dung`; loại: In chứng từ; model/xmlid: `cc1_hcm_recruitment.action_print_yeu_cau_tuyen_dung`
- Tài liệu người dùng: `nhan_su_luong/reports/yeu_cau_tuyen_dung.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_hcm_recruitment` | có | có | cc1/cc1_hcm_recruitment/data/ir_actions_report.xml record cc1_hcm_recruitment.action_print_yeu_cau_tuyen_dung |

## 2. Điểm vào


## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `cc1/cc1_hcm_recruitment/data/ir_actions_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_hcm_recruitment:action_print_yeu_cau_tuyen_dung

- Model: `hr.recruitment.request`; report_type: `controller`; report_name: `yeu_cau_tuyen_dung`; output_file: `pdf`
- print_report_name: `'[%s] Yêu cầu tuyển dụng' % (object.job_id.name or 'N/A')`
- Lớp action: cc1_hcm_recruitment (cc1/cc1_hcm_recruitment/data/ir_actions_report.xml)
- File mẫu: `cc1/cc1_hcm_recruitment/templates/ods/001_CC1_YEU_CAU_TUYEN_DUNG.ods`

## Bảng cột theo vòng lặp

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/8/13 | `data._object_.job_id.name or ''` |
| Sheet1/8/21 | `data._object_.level_id.name or ''` |
| Sheet1/9/13 | `data._object_.report_for_user_id.name or ''` |
| Sheet1/10/13 | `data._object_.expected_employees or ''` |
| Sheet1/11/13 | `data._object_.work_location_id.name or ''` |
| Sheet1/13/13 | `data._object_.department_id.name or ''` |
| Sheet1/15/13 | `data._object_.user_id.name or ''` |
| Sheet1/16/13 | `data._object_.user_id.employee_id.job_id.name or ''` |
| Sheet1/18/11 | `data._object_.replace_recruitment and '' or ''` |
| Sheet1/19/12 | `data._object_.replacement_reason == 'transfer' and '' or ''` |
| Sheet1/19/15 | `data._object_.replacement_reason == 'resignation' and '' or '' ; data._object_.date_end_replace and data._tools_.format_date(data._object_.date_end_replace) or ''` |
| Sheet1/19/23 | `data._object_.replace_recruitment == 'in_the_budget' and '' or ''` |
| Sheet1/19/26 | `data._object_.replace_recruitment == 'out_the_budget' and '' or ''` |
| Sheet1/21/11 | `data._object_.extra_recruitment and '' or ''` |
| Sheet1/21/23 | `data._object_.extra_recruitment == 'in_the_budget' and '' or ''` |
| Sheet1/21/26 | `data._object_.extra_recruitment == 'out_the_budget' and '' or ''` |
| Sheet1/23/11 | `data._object_.new_recruitment and '' or ''` |
| Sheet1/23/23 | `data._object_.new_recruitment == 'in_the_budget' and '' or ''` |
| Sheet1/23/26 | `data._object_.new_recruitment == 'out_the_budget' and '' or ''` |
| Sheet1/27/11 | `data._object_.with_context(bin_size=True).job_description_file and '' or ''` |
| Sheet1/31/13 | `data._object_.degree_id and data._object_.degree_id.name or ''` |
| Sheet1/31/26 | `data._object_.major_id and data._object_.major_id.name or ''` |
| Sheet1/32/15 | `data._object_.experience_years or ''` |
| Sheet1/33/15 | `data._object_.experience_details or ''` |
| Sheet1/33/25 | `data._object_.area_id and data._object_.area_id.name or ''` |
| Sheet1/34/13 | `data._object_.computer_exp or ''` |
| Sheet1/34/25 | `data._object_.foreign or ''` |
| Sheet1/35/18 | `data._object_.appearance_requirements and '' or ''` |
| Sheet1/35/20 | `data._object_.appearance_requirements and '' or ''` |
| Sheet1/35/23 | `data._object_.appearance_requirements or ''` |
| Sheet1/36/18 | `data._object_.certificate_requirements or ''` |
| Sheet1/36/21 | `data._object_.get_soft_skills_str()` |
| Sheet1/39/14 | `data._object_.qualificate_profile or ''` |
| Sheet1/40/14 | `data._object_.project_type or ''` |
| Sheet1/42/14 | `data._object_.certificate or ''` |
| Sheet1/45/13 | `data._object_.contract_type_id and data._object_.contract_type_id.name or ''` |
| Sheet1/45/22 | `data._object_.contract_duration or ''` |
| Sheet1/46/12 | `data._object_.resource_calendar_id.name or ''` |
| Sheet1/46/23 | `data._tools_.format_date(data._object_.date_expected or '')` |
| Sheet1/49/13 | `data.hr_department_legal_name or 'N/A'` |
| Sheet1/49/17 | `data.company.hr_department_id.sudo().manager_id.job_id.name or 'N/A'` |
| Sheet1/52/5 | `data._object_.get_workflow_signing_data('TPB').get('status', '') or ''` |
| Sheet1/52/9 | `data._object_.get_workflow_signing_data('GDK_PTGDCN').get('status', '') or ''` |
| Sheet1/52/13 | `data._object_.get_workflow_signing_data('PHCNS').get('status', '') or ''` |
| Sheet1/52/17 | `data._object_.get_workflow_signing_data('GDKHCNS').get('status', '') or ''` |
| Sheet1/52/24 | `data._object_.get_workflow_signing_data('TGD').get('status', '') or ''` |
| Sheet1/55/5 | `data._object_.get_workflow_signing_data('TPB').get('user', '') or ''` |
| Sheet1/55/9 | `data._object_.get_workflow_signing_data('GDK_PTGDCN').get('user', '') or ''` |
| Sheet1/55/13 | `data._object_.get_workflow_signing_data('PHCNS').get('user', '') or ''` |
| Sheet1/55/17 | `data._object_.get_workflow_signing_data('GDKHCNS').get('user', '') or ''` |
| Sheet1/55/24 | `data._object_.get_workflow_signing_data('TGD').get('user', '') or ''` |
| Sheet1/56/5 | `data._object_.get_workflow_signing_data('TPB').get('date', '') or '……………….'` |
| Sheet1/56/9 | `data._object_.get_workflow_signing_data('GDK_PTGDCN').get('date', '') or '……………….'` |
| Sheet1/56/13 | `data._object_.get_workflow_signing_data('PHCNS').get('date', '') or '……………….'` |
| Sheet1/56/18 | `data._object_.get_workflow_signing_data('GDKHCNS').get('date', '') or '……………….'` |
| Sheet1/56/24 | `data._object_.get_workflow_signing_data('TGD').get('date', '') or '……………….'` |
| Sheet1/61/6 | `data._object_.job_id and data._tools_.formatLang(data._object_.job_id.wage)[:-3] or 0` |

## Nhãn tĩnh

PHIẾU YÊU CẦU TUYỂN DỤNG, Số hiệu: CC1-HR-01.F1Lần ban hành: 02, 1., Vị trí tuyển dụng, 1.1., Chức danh:, 1.2., Báo cáo cho:, 1.3., Số lượng:, 1.4., Nơi làm việc:, 2., Phòng/Ban, 2.1., Phòng/Ban:, 3., Người đề nghị, 3.1., Người đề nghị:, 3.2., Chức vụ:, 4., Lý do tuyển dụng, 4.1., Tuyển thay thế, Thuộc Ngân Sách, Ngoài Ngân sách, 4.2., Tuyển thêm, 4.3., Tuyển vị trí mới (kèm theo Mô tả ), 5., Tài liệu đính kèm, 5.1., , Đơn xin nghỉ việc/ Đánh giá kết thúc HĐLĐ, 5.2., Mô tả công việc được duyệt, 5.3., , Sơ đồ tổ chức được duyệt, 5.4., , Tài liệu khác (giải pháp tiết kiệm ngân sách,…), 6., Yêu cầu về ứng viên, 6.1., Trình độ:, 6.2., Chuyên ngành:, 6.3., Kinh nghiệm:, Số năm:, Chi tiết:, 6,4, Lĩnh vực:, 6.5., Vi tính:, 6.6., Ngoại ngữ:, 6.7., Các yêu cầu khác:, Ngoại hình, Chứng chỉ:, 7., Phần dành riêng cho các vị trí thuộc khối xây lắp, 7.1., Hồ sơ năng lực:, 7.2., Loại/quy mô dự án:, 7.3., Chứng chỉ:, 8., Loại và thời hạn hợp đồng, 8.1., Loại hợp đồng:, 8.2., Thời gian hợp đồng:, 8.3., 8.4., Ngày bắt đầu dự kiến:, Trưởng Phòng/Ban, GĐ Khối/ Phó TGĐ Chức năng, Tổng Giám đốc, PHẦN CỦA NHÂN SỰ:, (Phòng/Ban vui lòng không điền thông tin vào phần này), (Cùng cấp bậc trong phòng ban), Mức lương TA đề xuất: …......................................................................., Mức lương phù hợp: tối đa bằng:, THÔNG TIN NHÂN SỰ MỚI:, MSNV: ……….………….., Họ và tên: ……………………………………………..……, Ngày bắt đầu: ………………………

## Điều kiện (if)

## custom_report()
- cc1_hcm_recruitment `cc1/cc1_hcm_recruitment/models/recruitment_request.py:271` (hr.recruitment.request) nhánh=không; khớp báo cáo này=False; khóa=['company', 'hr_department_legal_name']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 0
- Không thấy trường thiếu.
