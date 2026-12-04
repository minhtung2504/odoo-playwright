# Hồ sơ kỹ thuật: Thông tin ứng viên

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `e7d8153bceef6dbfc5c302372069e1fe`). Không chép code.

- report_id: `cc1_hcm_recruitment:action_print_thong_tin_ung_vien`; loại: In chứng từ; model/xmlid: `cc1_hcm_recruitment.action_print_thong_tin_ung_vien`
- Tài liệu người dùng: `nhan_su_luong/reports/thong_tin_ung_vien.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_hcm_recruitment` | có | có | cc1/cc1_hcm_recruitment/data/ir_actions_report.xml record cc1_hcm_recruitment.action_print_thong_tin_ung_vien |

## 2. Điểm vào


## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `cc1/cc1_hcm_recruitment/data/ir_actions_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_hcm_recruitment:action_print_thong_tin_ung_vien

- Model: `hr.applicant`; report_type: `controller`; report_name: `thong_tin_ung_vien`; output_file: `pdf`
- print_report_name: `'[%s] Thông tin ứng viên' % (object.partner_name or 'N/A')`
- Lớp action: cc1_hcm_recruitment (cc1/cc1_hcm_recruitment/data/ir_actions_report.xml)
- File mẫu: `cc1/cc1_hcm_recruitment/templates/ods/003_CC1_THONG_TIN_UNG_VIEN.ods`

## Bảng cột theo vòng lặp

Vòng lặp `i, relative in enumerate(data._object_.relative_ids.filtered(lambda r: r.is_emergency_contact), 1)` (sheet Sheet1, hàng thân 23)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | 1. Vietcombank: / 2. Viettinbank: | `str(i)` |
| 2 | 2. Viettinbank: (đoán: ô gộp) | `relative.contact_name or ''` |
| 7 | 2. Viettinbank: (đoán: ô gộp) | `relative.relative_mobile or ''` |
| 10 | 4. SHB: (đoán: ô gộp) | `relative.type and dict(relative._fields['type']._description_selection(data._object_.env)).get(relative.type) or ''` |

Vòng lặp `relative in data._object_.relative_ids` (sheet Sheet1, hàng thân 32)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Họ và tên | `relative.contact_name or ''` |
| 3 | Ngày tháng năm sinh | `relative.relative_birthday and data._tools_.format_date(relative.relative_birthday) or ''` |
| 4 | Quan hệ | `relative.type and dict(relative._fields['type']._description_selection(data._object_.env)).get(relative.type) or ''` |
| 5 | Nghề nghiệp | `relative.relative_function or ''` |
| 7 | Địa chỉ thường trú | `relative.contact_address_text or ''` |

Vòng lặp `education in data._object_.resume_line_education_ids` (sheet Sheet1, hàng thân 43)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Tên trường đào tạo | `education.name or ''` |
| 3 | Thời gian / Từ(tháng, năm) | `data._tools_.format_date(education.date_start or '')` |
| 4 | Thời gian / Đến(tháng, năm) | `data._tools_.format_date(education.date_end or '')` |
| 5 | Chuyên ngành đào tạo | `education.major_id and education.major_id.name or ''` |
| 10 | Loại Bằng cấp(chính quy,nghề,.) | `education.degree_id and education.degree_id.name or ''` |

Vòng lặp `certificate in data._object_.resume_line_certificate_ids` (sheet Sheet1, hàng thân 54)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Tên Chứng chỉ/Tín chỉ(Lĩnh vực hành nghề) | `certificate.name or ''` |
| 3 | Thời hạn / Từ(tháng, năm) | `data._tools_.format_date(certificate.date_start or '')` |
| 4 | Thời hạn / Đến(tháng, năm) | `data._tools_.format_date(certificate.date_end or '')` |
| 5 | Đơn vị cấp | `certificate.university_id and certificate.university_id.name or ''` |
| 10 | Hạng | `certificate.ranking or ''` |

Vòng lặp `skill in data._object_.skill_computer_ids` (sheet Sheet1, hàng thân 65)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Vi tính | `skill.skill_id and skill.skill_id.name or ''` |
| 2 | Tên các ứng dụng | `skill.notes or ''` |
| 9 | Bằng cấp | `skill.degree or ''` |

Vòng lặp `skill in data._object_.skill_language_ids` (sheet Sheet1, hàng thân 75)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Ngoại ngữ | `skill.skill_id and skill.skill_id.name or ''` |
| 2 | Nghe | `skill.languages_listen or ''` |
| 4 | Nói | `skill.languages_speak or ''` |
| 6 | Đọc | `skill.languages_read or ''` |
| 8 | Viết | `skill.languages_write or ''` |
| 9 | Bằng cấp | `skill.degree or ''` |

Vòng lặp `relative in data._object_.relative_ids.filtered(lambda r: r.worked_cc1)` (sheet Sheet1, hàng thân 88)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Họ và tên | `relative.contact_name or ''` |
| 3 | Chức vụ | `relative.relative_function or ''` |
| 8 | Quan hệ | `relative.type and dict(relative._fields['type']._description_selection(data._object_.env)).get(relative.type) or ''` |

Vòng lặp `experience in data._object_.resume_line_experience_ids` (sheet Sheet1, hàng thân 99)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Tên công ty | `experience.name or ''` |
| 3 | Thời gian làm việc / Từ(tháng, năm) | `data._tools_.format_date(experience.date_start or '')` |
| 4 | Thời gian làm việc / Đến(tháng, năm) | `data._tools_.format_date(experience.date_end or '')` |
| 5 | Vị trí đảm nhận cuối cùng tại Công ty | `experience.position or ''` |
| 10 | Lý do nghỉ việc | `experience.reason_leaving or ''` |

Vòng lặp `project in data._object_.resume_line_project_ids` (sheet Sheet1, hàng thân 110)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Tên dự án | `project.name or ''` |
| 3 | Vị trí đảm nhận | `project.position or ''` |
| 5 | Thời gian làm việc / Từ(tháng, năm) | `data._tools_.format_date(project.date_start or '')` |
| 6 | Thời gian làm việc / Đến(tháng, năm) | `data._tools_.format_date(project.date_end or '')` |
| 7 | Lĩnh vực (DD, CN, GT, HTKT) | `project.project_type or ''` |
| 8 | Quy mô và Giá trị dự án | `project.project_scale or ''` |
| 9 | Hạng mục công trình (cấp 1,2,…) | `project.project_category_level or ''` |
| 10 | Loại dự án(Đầu tư công, Tư nhân, FDI, …) | `project.project_funding_type or ''` |

Vòng lặp `reference in data._object_.applicant_reference_ids` (sheet Sheet1, hàng thân 148)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Người liên hệ | `reference.partner_name or ''` |
| 2 | Chức vụ | `reference.function or ''` |
| 5 | Quan hệ | `reference.relation or ''` |
| 8 | Công ty | `reference.company_name or ''` |
| 10 | Điện thoại | `reference.mobile or ''` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/4/2 | `data._object_.job_id and data._object_.job_id.name or ''` |
| Sheet1/5/2 | `data._tools_.formatLang(data._object_.salary_acceptable_expected)[:-3]` |
| Sheet1/5/7 | `data._tools_.formatLang(data._object_.salary_expected)[:-3]` |
| Sheet1/7/2 | `data._object_.partner_name or ''` |
| Sheet1/7/7 | `data._object_.gender and dict(data._object_._fields['gender']._description_selection(data._object_.env)).get(data._object_.gender) or ''` |
| Sheet1/8/2 | `data._tools_.format_date(data._object_.birth_date or '')` |
| Sheet1/8/4 | `data._object_.place_of_birth or ''` |
| Sheet1/9/2 | `data._object_.identity_card or ''` |
| Sheet1/9/4 | `data._tools_.format_date(data._object_.identity_card_date or '')` |
| Sheet1/9/7 | `data._object_.identity_card_place or ''` |
| Sheet1/10/2 | `data._object_.identification_id or ''` |
| Sheet1/10/4 | `data._tools_.format_date(data._object_.identification_date or '')` |
| Sheet1/10/6 | `data._tools_.format_date(data._object_.identification_expire_date or '')` |
| Sheet1/10/9 | `data._object_.identification_place or ''` |
| Sheet1/11/2 | `data._object_.marital and dict(data._object_._fields['marital']._description_selection(data._object_.env)).get(data._object_.marital) or ''` |
| Sheet1/11/4 | `data._object_.sinid or ''` |
| Sheet1/11/7 | `data._object_.hospital_id.name or ''` |
| Sheet1/12/2 | `str(data._object_.weight)` |
| Sheet1/12/4 | `str(data._object_.height)` |
| Sheet1/12/7 | `data._object_.emp_tax or ''` |
| Sheet1/13/2 | `data._object_.country_id and data._object_.country_id.name or ''` |
| Sheet1/13/4 | `data._object_.ethnic_id and data._object_.ethnic_id.name or ''` |
| Sheet1/13/7 | `data._object_.religion_id and data._object_.religion_id.name or ''` |
| Sheet1/14/2 | `data._object_._get_address_contact()` |
| Sheet1/15/2 | `data._object_._get_address_contact('temporary')` |
| Sheet1/16/2 | `data._object_.partner_mobile or ''` |
| Sheet1/16/6 | `data._object_.email_from or ''` |
| Sheet1/18/2 | `data._object_.vietcombank_account or ''` |
| Sheet1/18/9 | `data._object_.bidv_account or ''` |
| Sheet1/19/2 | `data._object_.viettinbank_account or ''` |
| Sheet1/19/9 | `data._object_.shb_account or ''` |
| Sheet1/23/1 | `str(i)` |
| Sheet1/23/2 | `relative.contact_name or ''` |
| Sheet1/23/7 | `relative.relative_mobile or ''` |
| Sheet1/23/10 | `relative.type and dict(relative._fields['type']._description_selection(data._object_.env)).get(relative.type) or ''` |
| Sheet1/32/1 | `relative.contact_name or ''` |
| Sheet1/32/3 | `relative.relative_birthday and data._tools_.format_date(relative.relative_birthday) or ''` |
| Sheet1/32/4 | `relative.type and dict(relative._fields['type']._description_selection(data._object_.env)).get(relative.type) or ''` |
| Sheet1/32/5 | `relative.relative_function or ''` |
| Sheet1/32/7 | `relative.contact_address_text or ''` |
| Sheet1/43/1 | `education.name or ''` |
| Sheet1/43/3 | `data._tools_.format_date(education.date_start or '')` |
| Sheet1/43/4 | `data._tools_.format_date(education.date_end or '')` |
| Sheet1/43/5 | `education.major_id and education.major_id.name or ''` |
| Sheet1/43/10 | `education.degree_id and education.degree_id.name or ''` |
| Sheet1/54/1 | `certificate.name or ''` |
| Sheet1/54/3 | `data._tools_.format_date(certificate.date_start or '')` |
| Sheet1/54/4 | `data._tools_.format_date(certificate.date_end or '')` |
| Sheet1/54/5 | `certificate.university_id and certificate.university_id.name or ''` |
| Sheet1/54/10 | `certificate.ranking or ''` |
| Sheet1/65/1 | `skill.skill_id and skill.skill_id.name or ''` |
| Sheet1/65/2 | `skill.notes or ''` |
| Sheet1/65/9 | `skill.degree or ''` |
| Sheet1/75/1 | `skill.skill_id and skill.skill_id.name or ''` |
| Sheet1/75/2 | `skill.languages_listen or ''` |
| Sheet1/75/4 | `skill.languages_speak or ''` |
| Sheet1/75/6 | `skill.languages_read or ''` |
| Sheet1/75/8 | `skill.languages_write or ''` |
| Sheet1/75/9 | `skill.degree or ''` |
| Sheet1/83/6 | `data._object_.has_deformity and '' or '' ; data._object_.has_deformity and '' or '' ; data._object_.deformity or ''` |
| Sheet1/88/1 | `relative.contact_name or ''` |
| Sheet1/88/3 | `relative.relative_function or ''` |
| Sheet1/88/8 | `relative.type and dict(relative._fields['type']._description_selection(data._object_.env)).get(relative.type) or ''` |
| Sheet1/99/1 | `experience.name or ''` |
| Sheet1/99/3 | `data._tools_.format_date(experience.date_start or '')` |
| Sheet1/99/4 | `data._tools_.format_date(experience.date_end or '')` |
| Sheet1/99/5 | `experience.position or ''` |
| Sheet1/99/10 | `experience.reason_leaving or ''` |
| Sheet1/110/1 | `project.name or ''` |
| Sheet1/110/3 | `project.position or ''` |
| Sheet1/110/5 | `data._tools_.format_date(project.date_start or '')` |
| Sheet1/110/6 | `data._tools_.format_date(project.date_end or '')` |
| Sheet1/110/7 | `project.project_type or ''` |
| Sheet1/110/8 | `project.project_scale or ''` |
| Sheet1/110/9 | `project.project_category_level or ''` |
| Sheet1/110/10 | `project.project_funding_type or ''` |
| Sheet1/118/3 | `data._object_.accept_shift == 'yes' and '' or ''` |
| Sheet1/118/5 | `data._object_.accept_shift == 'no' and '' or ''` |
| Sheet1/118/7 | `data._object_.accept_shift == 'other' and '' or '' ; data._object_.shift_note or ''` |
| Sheet1/119/3 | `data._object_.accept_business_trip == 'yes' and '' or ''` |
| Sheet1/119/5 | `data._object_.accept_business_trip == 'no' and '' or ''` |
| Sheet1/119/7 | `data._object_.accept_business_trip == 'other' and '' or '' ; data._object_.business_trip_note or ''` |
| Sheet1/120/3 | `data._object_.strengths or ''` |
| Sheet1/121/3 | `data._object_.weakness or ''` |
| Sheet1/122/3 | `data._object_.interest or ''` |
| Sheet1/124/1 | `data._object_.source_id and '' or ''` |
| Sheet1/124/2 | `data._object_.source_id and data._object_.source_id.name or ''` |
| Sheet1/126/1 | `data._object_.recommender and '' or '' ; data._object_.recommender or ''` |
| Sheet1/127/1 | `data._object_.other_source and '' or '' ; data._object_.other_source or ''` |
| Sheet1/129/1 | `data._object_.availability and '' or ''` |
| Sheet1/129/3 | `data._object_.availability and '' or '' ; data._tools_.format_date(data._object_.availability or '')` |
| Sheet1/132/6 | `data._object_.has_criminal_prosecution and '' or '' ; data._object_.has_criminal_prosecution and '' or '' ; data._object_.criminal_prosecution or ''` |
| Sheet1/142/8 | `data._object_.partner_name or ''` |
| Sheet1/148/1 | `reference.partner_name or ''` |
| Sheet1/148/2 | `reference.function or ''` |
| Sheet1/148/5 | `reference.relation or ''` |
| Sheet1/148/8 | `reference.company_name or ''` |
| Sheet1/148/10 | `reference.mobile or ''` |
| Sheet1/158/1 | `data._object_.job_id.name or ''` |
| Sheet1/158/7 | `data._object_.level_id.name or ''` |
| Sheet1/159/1 | `data._tools_.format_date(data._object_.date_receive_job or '')` |
| Sheet1/159/7 | `data._object_._get_applicant_probation_info().get('number_of_days', 0)` |
| Sheet1/161/2 | `data._object_.contract_type_id.value_duration ; data._object_.contract_type_id.contract_duration_unit == 'months' and 'tháng' or 'ngày'` |
| Sheet1/166/1 | `data._tools_.formatLang(sum([data._object_.salary_proposed, data._object_._get_advatage_amount_by_contract_type('HTNO')]))[:-3]` |
| Sheet1/168/1 | `data.hr_department_legal_name or 'N/A'` |
| Sheet1/168/3 | `data.company.hr_department_id.sudo().manager_id.job_id.name or 'N/A'` |
| Sheet1/171/1 | `data._object_.get_workflow_signing_data('PHCNS').get('status', '') or ''` |
| Sheet1/171/3 | `data._object_.get_workflow_signing_data('GDKHCNS').get('status', '') or ''` |
| Sheet1/171/6 | `data._object_.get_workflow_signing_data('TGD').get('status', '') or ''` |
| Sheet1/171/9 | `data._object_.get_workflow_signing_data('CT').get('status', '') or ''` |
| Sheet1/174/1 | `data._object_.get_workflow_signing_data('PHCNS').get('user', '') or ''` |
| Sheet1/174/3 | `data._object_.get_workflow_signing_data('GDKHCNS').get('user', '') or ''` |
| Sheet1/174/6 | `data._object_.get_workflow_signing_data('TGD').get('user', '') or ''` |
| Sheet1/174/9 | `data._object_.get_workflow_signing_data('CT').get('user', '') or ''` |
| Sheet1/175/1 | `data._object_.get_workflow_signing_data('PHCNS').get('date', '')` |
| Sheet1/175/3 | `data._object_.get_workflow_signing_data('GDKHCNS').get('date', '')` |
| Sheet1/175/6 | `data._object_.get_workflow_signing_data('TGD').get('date', '')` |
| Sheet1/175/9 | `data._object_.get_workflow_signing_data('CT').get('date', '')` |

## Nhãn tĩnh

THÔNG TIN ỨNG VIÊN, Số hiệu: CC1-HR-01.F3, Lần ban hành: 02, Chức danh/vị trí dự tuyển:, Mức lương gộp chấp nhận được :, Mức lương gộp mong muốn:, I. Thông tin cá nhân, Họ và tên:, Ngày tháng năm sinh:, CMND số:, CCCD số:, Tình trạng hôn nhân:, Chỉ số cân nặng:, Quốc tịch:, Địa chỉ thường trú:, Địa chỉ liên lạc:, Điện thoại:, II. Thông tin số tài khoản ngân hàng, 1. Vietcombank:, 3. BIDV:, 2. Viettinbank:, 4. SHB:,  Chưa có STK thuộc các ngân hàng trên, III. Thông tin liên hệ khẩn cấp, SĐT:, Mối quan hệ:, 1. Họ và tên:, ………………………………………………………….., SĐT:, ……………………………, Mối quan hệ:, ……………………………….., 2. Họ và tên:, ………………………………………………………….., SĐT:, ……………………………, Mối quan hệ:, ……………………………….., IV. Thông tin thân nhân(Cha/Mẹ/Vợ/Chồng/Con), Họ và tên, Ngày tháng năm sinh, Quan hệ, Nghề nghiệp, Địa chỉ thường trú, V. Trình độ chuyên môn (liệt kê từ Đào tạo nghề; Trung cấp trở lên _ vui lòng gửi kèm bằng cấp bằng file PDF), Tên trường đào tạo, Thời gian, Chuyên ngành đào tạo, Loại Bằng cấp(chính quy,nghề,.), Từ(tháng, năm), Đến(tháng, năm), VI. Các chứng chỉ/tín chỉ ngành nghề khác (vui lòng gửi kèm chứng chỉ/tín chỉ bằng file PDF), Tên Chứng chỉ/Tín chỉ(Lĩnh vực hành nghề), Thời hạn, Đơn vị cấp, Hạng, Từ(tháng, năm), Đến(tháng, năm), VII. Kỹ năng vi tính, ngoại ngữ, kỹ năng khác, 1. Kỹ năng vi tính, Vi tính, Tên các ứng dụng, Bằng cấp, 2. Kỹ năng ngoại ngữ, Ngoại ngữ, Nghe, Nói, Đọc, Viết, Bằng cấp, VIII. Tình trạng sức khỏe, Bạn có dị tật bẩm sinh nào không? Nếu có, ghi chi tiết, Bạn có mắc bệnh nguy hiểm nào hay bị giải phẫu trong 2 năm qua không?, ¨ Không¨ Có (chi tiết)………………………………………………………………………….., IX. Thân nhân CC1 (Liệt kê họ hàng và gia đình hiện đang làm việc tại CC1), Họ và tên, Chức vụ, Quan hệ, X. Quá trình làm việc (liệt kê trình tự theo thời gian, bắt đầu công việc gần đây nhất), Tên công ty, Thời gian làm việc, Vị trí đảm nhận cuối cùng tại Công ty, Lý do nghỉ việc, Từ(tháng, năm), Đến(tháng, năm), XI. Các dự án đã tham gia (nếu có) - Dành cho các ứng viên ứng tuyển các vị trí thuộc Khối Xây Lắp, Tên dự án, Vị trí đảm nhận, Thời gian làm việc, Lĩnh vực (DD, CN, GT, HTKT), Quy mô và Giá trị dự án, Hạng mục công trình (cấp 1,2,…), Loại dự án(Đầu tư công, Tư nhân, FDI, …), Xác nhận của Chủ đầu tư (nếu có), Từ(tháng, năm), Đến(tháng, năm), XII. Thông tin khác, Bạn có sẵn sàng làm việc theo ca không?, Bạn có thể đi công tác không?, Điểm mạnh của bạn là gì?, Điểm yếu của bạn là gì?, Sở thích của bạn là gì?, Nguồn thông tin tuyển dụng, ¨ Qua các trang tuyển dụng:, Khi nào bạn có thể nhận việc nếu được tuyển dụng?, CAM KẾT, Bạn đã từng bị truy cứu trách nhiệm hình sự chưa ?, Tôi cam đoan những thông tin kê khai trên hoàn toàn đúng sự thật. Nếu có bất kỳ sự không trung thực là cơ sở để công ty loại hồ sơ, cho thôi việc hoặc các hình thức kỷ luật khi được tuyển dụng làm việc tại công ty., .........., ngày ...... tháng ...... năm 202…, Người dự tuyển, (ký, ghi rõ họ tên), THẨM CHỨNG/THẨM TRA LÝ LỊCH, Người liên hệ, Chức vụ, Quan hệ, Công ty, Điện thoại, PH

## Điều kiện (if)
- `not data._object_.relative_ids.filtered(lambda r: r.is_emergency_contact)`
- `not data._object_.relative_ids`
- `not data._object_.resume_line_education_ids`
- `not data._object_.resume_line_certificate_ids`
- `not data._object_.skill_computer_ids`
- `not data._object_.skill_language_ids`
- `not data._object_.relative_ids.filtered(lambda r: r.worked_cc1)`
- `not data._object_.resume_line_experience_ids`
- `not data._object_.resume_line_project_ids`
- `not data._object_.applicant_reference_ids`
- `data._object_.contract_type_id and data._object_.contract_type_id.value_duration > 0`
- `data._object_.contract_type_id and data._object_.contract_type_id.value_duration <= 0`

## custom_report()
- cc1_hcm_recruitment `cc1/cc1_hcm_recruitment/models/hr_applicant.py:1211` (hr.applicant) nhánh=['cc1_thay_doi_tinh_trang_nhan_su', 'cc1_thu_moi_nhan_viec']; khớp báo cáo này=False; khóa=['company', 'company_contact', 'contract', 'hr_department_legal_name', 'hr_department_legal_name_short', 'management_info', 'probation', 'probation_info', 'salary_bracket', 'salary_gap']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 0
- Không thấy trường thiếu.
