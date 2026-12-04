# Hồ sơ kỹ thuật: Mẫu mã QR cho Thông tin Ứng viên

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `3766c4f0d9fb1530541bf16271c8689a`). Không chép code.

- report_id: `cc1_hcm_recruitment:action_report_form_applicant_info_qr_code`; loại: In chứng từ; model/xmlid: `cc1_hcm_recruitment.action_report_form_applicant_info_qr_code`
- Tài liệu người dùng: `nhan_su_luong/reports/mau_ma_qr_cho_thong_tin_ung_vien.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_hcm_recruitment` | có | có | cc1/cc1_hcm_recruitment/report/hr_applicant_qr_code_report.xml record cc1_hcm_recruitment.action_report_form_applicant_info_qr_code |

## 2. Điểm vào


## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `cc1/cc1_hcm_recruitment/report/hr_applicant_qr_code_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_hcm_recruitment:action_report_form_applicant_info_qr_code

- Model: `hr.applicant`; report_type: `qweb-html`; report_name: `cc1_hcm_recruitment.report_form_applicant_info_qr_code`; output_file: `-`
- print_report_name: `'Applicant Information - %s' % (object.partner_name)`
- Lớp action: cc1_hcm_recruitment (cc1/cc1_hcm_recruitment/report/hr_applicant_qr_code_report.xml)

## QWeb
- Template: `cc1_hcm_recruitment.report_form_applicant_info_qr_code`; t-call: ['web.basic_layout', 'web.html_container']
- Chuỗi kế thừa: cc1_hcm_recruitment.report_form_applicant_info_qr_code (cc1/cc1_hcm_recruitment/report/hr_applicant_qr_code_report.xml)

Vòng lặp: `o in docs`

Ô in ra:
- `{'tag': 'img', 't-att-src': 'image_data_uri(o._get_form_applicant_info_qr_code_value())'}`

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 1
- Không thấy trường thiếu.
