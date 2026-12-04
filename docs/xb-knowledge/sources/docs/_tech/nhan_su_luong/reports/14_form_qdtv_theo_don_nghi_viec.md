# Hồ sơ kỹ thuật: 14. FORM_QĐTV_THEO ĐƠN NGHỈ VIỆC

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `eddd5d1bddcb57690d67ea41f36cba4e`). Không chép code.

- report_id: `cc1_hr_reclassify:action_print_14_form_qdtv_theo_don_nghi_viec_template`; loại: In chứng từ; model/xmlid: `cc1_hr_reclassify.action_print_14_form_qdtv_theo_don_nghi_viec_template`
- Tài liệu người dùng: `nhan_su_luong/reports/14_form_qdtv_theo_don_nghi_viec.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_hr_reclassify` | có | có | cc1/cc1_hr_reclassify/data/actions_report.xml record cc1_hr_reclassify.action_print_14_form_qdtv_theo_don_nghi_viec_template |

## 2. Điểm vào


## 6. File nguồn

- `cc1/cc1_hr_reclassify/data/actions_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_hr_reclassify:action_print_14_form_qdtv_theo_don_nghi_viec_template

- Model: `hr.reclassify.employee`; report_type: `controller`; report_name: `14_form_qdtv_theo_don_nghi_viec`; output_file: `pdf`
- print_report_name: `'[%s] 14. FORM_QĐTV_THEO ĐƠN NGHỈ VIỆC' % (object.employee_id.name or 'N/A')`
- Lớp action: cc1_hr_reclassify (cc1/cc1_hr_reclassify/data/actions_report.xml)
- File mẫu: `cc1/cc1_hr_reclassify/templates/14_form_qdtv_theo_don_nghi_viec_template.odt`

## Bảng cột theo vòng lặp

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Bảng1/2/1 | `data['_object_'].employee_id.code ; data['_object_'].effective_date and data['_object_'].effective_date.strftime('%Y') or ''` |
| Bảng1/2/2 | `data['_object_'].start_date and data['_object_'].start_date.strftime('%d') or '' ; data['_object_'].start_date and data['_object_'].start_date.strftime('%m') or '' ; data['_object_'].start_date and data['_object_'].start_date.strftime('%Y') or ''` |
| Bảng2/1/2 | `data['_object_'].company_id.name or '' ; data['_object_'].employee_id.gender == 'male' and 'Ông' or 'Bà' ; data['_object_'].employee_id.name or '' ; data['_object_'].employee_id.code ; data['_object_'].current_job_id.name or '' ; data['_object_'].current_department_id.name or '' ; data['_object_'].employee_id.first_contract_date.strftime('%d/%m/%Y') if data['_object_'].employee_id.first_contract_date else '' ; data['_object_'].effective_date.strftime('%d/%m/%Y') if data['_object_'].effective_date else ''` |
| Bảng2/2/2 | `data['_object_'].employee_id.gender == 'male' and 'Ông' or 'Bà' ; data['_object_'].employee_id.name or ''` |
| Bảng2/3/2 | `data['_object_'].employee_id.gender == 'male' and 'Ông' or 'Bà' ; data['_object_'].employee_id.name or ''` |
| Bảng3/1/2 | `data['_object_'].use_authorized_signatory and 'TỔNG GIÁM ĐỐC ỦY QUYỀN' or 'TỔNG GIÁM ĐỐC' ; data['_object_'].signer_id.name or ''` |
| p/6/0 | `(data['_object_'].company_id.name or '').upper()` |
| p/8/0 | `data['_object_'].company_id.name or ''` |
| p/9/0 | `data['_object_'].employee_id.gender == 'male' and 'Ông' or 'Bà' ; data['_object_'].employee_id.name or ''` |

## Nhãn tĩnh

CỘNG HOÀ XÃ HỘI CHỦ NGHĨA VIỆT NAMĐộc lập - Tự do - Hạnh phúc, Điều 1., Điều 2., Điều 3., Nơi nhận:- Như Điều 3;- Lưu: P. QTNNL., QUYẾT ĐỊNH, Về việc Kết thúc Hợp đồng Lao động, TỔNG GIÁM ĐỐC, Căn cứ Bộ Luật Lao Động hiện hành của nước Cộng hòa Xã hội Chủ nghĩa Việt Nam và các văn bản hướng dẫn thi hành có liên quan;, QUYẾT ĐỊNH

## Điều kiện (if)

## custom_report()
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 14
- Không thấy trường thiếu.
