# Hồ sơ kỹ thuật: Báo cáo NCR

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `14f74efc276ae7adae9b8afccb4895ee`). Không chép code.

- report_id: `xb_project_audit:project_audit_ncr_action_report`; loại: In chứng từ; model/xmlid: `xb_project_audit.project_audit_ncr_action_report`
- Tài liệu người dùng: `du_an_thi_cong/reports/bao_cao_ncr.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_project_audit` | có | có | project/xb_project_audit/reports/project_audit_report.xml record xb_project_audit.project_audit_ncr_action_report |
| `hotfix_project_audit_report` | không | có | hotfix/hotfix_project_audit_report/data/report_templates.xml record xb_project_audit.project_audit_ncr_action_report |

## 2. Điểm vào


## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `project/xb_project_audit/reports/project_audit_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: xb_project_audit:project_audit_ncr_action_report

- Model: `project.audit.ncr`; report_type: `controller`; report_name: `project_audit_ncr_xlsx`; output_file: `pdf`
- print_report_name: `'Project Audit NCR Report-%s' % (object.name or '')`
- Lớp action: hotfix_project_audit_report (hotfix/hotfix_project_audit_report/data/report_templates.xml); xb_project_audit (project/xb_project_audit/reports/project_audit_report.xml)
- File mẫu: `project/xb_project_audit/templates/project_audit_ncr_template.ods`

## Bảng cột theo vòng lặp

Vòng lặp `evidence_attachment in data['ncr_report']['evidence_attachments']` (sheet Sheet1, hàng thân 18)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 2 | ? | `(evidence_attachment.name or '') + ((' (' + evidence_attachment.url + ')') if evidence_attachment.type == 'url' and evidence_attachment.url else '')` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/1/5 | `data['_object_'].project_id.name or ''` |
| Sheet1/2/5 | `data['ncr_report']['issued_date']` |
| Sheet1/3/5 | `data['ncr_report']['number']` |
| Sheet1/7/2 | `format_multiline(data['_tools_']['html2plaintext'](data['ncr_report']['description']))` |
| Sheet1/12/2 | `data['_object_'].create_uid.name or ''` |
| Sheet1/12/7 | `data['ncr_report']['issued_date']` |
| Sheet1/14/7 | `data['_object_'].completion_date.strftime('%d/%m/%Y') if data['_object_'].completion_date else ''` |
| Sheet1/18/2 | `(evidence_attachment.name or '') + ((' (' + evidence_attachment.url + ')') if evidence_attachment.type == 'url' and evidence_attachment.url else '')` |
| Sheet1/20/2 | `data['_object_'].user_id.name or ''` |
| Sheet1/23/2 | `format_multiline('\n\n'.join(line.recommendation for line in data['_object_'].line_ids.sorted('sequence') if line.recommendation))` |
| Sheet1/25/2 | `format_multiline(data['ncr_report']['processing_results'])` |
| Sheet1/31/2 | `format_multiline(data['ncr_report']['root_causes'])` |
| Sheet1/33/2 | `format_multiline(data['ncr_report']['preventive_actions'])` |
| Sheet1/37/2 | `'Giám đốc Dự án: (Ký và ghi rõ họ tên) ' + data['ncr_report']['director_review']['name']` |
| Sheet1/37/9 | `data['ncr_report']['director_review']['pass_box'] + ' Đạt'` |
| Sheet1/37/11 | `data['ncr_report']['director_review']['fail_box'] + ' Không đạt'` |
| Sheet1/39/2 | `'Ngày ' + data['ncr_report']['director_review']['date']` |
| Sheet1/41/8 | `data['ncr_report']['quality_review']['pass_box'] + ' Đạt'` |
| Sheet1/41/10 | `data['ncr_report']['quality_review']['fail_box'] + ' Không đạt'` |
| Sheet1/42/2 | `'Ký tên: ' + data['ncr_report']['quality_review']['name']` |
| Sheet1/43/2 | `'Ngày ' + data['ncr_report']['quality_review']['date']` |

## Nhãn tĩnh

Dự án:, Ngày:, Số:, BÁO CÁO SỰ KHÔNG PHÙ HỢP (NCR), 1, 1.1 Mô tả sự không phù hợp (KPH):, Hình ảnh theo phụ lục đính kèm (nếu có), Ký tên:, Tài liệu/dẫn chứng kèm theo (nếu có):, 2, 2.1 Đề xuất phương án xử lý nhằm khắc phục sự KPH:, 2.2 Xử lý sự KPH: (Kết quả thực hiện), Hình ảnh theo phụ lục đính kèm (nếu có), 2.3 Phân tích nguyên nhân gốc rễ gây ra sự KPH:, 2.4 Đề nghị hành động phòng ngừa:, 2.5 Kiểm tra thực hiện:, 3, Xem xét hành động xử lý/phòng ngừa, đóng phiếu NCR:, Phòng Quản lý chất lượng

## Điều kiện (if)

## custom_report()
- hotfix_project_audit_report `hotfix/hotfix_project_audit_report/models/project_audit_ncr.py:237` (project.audit.ncr) nhánh=không; khớp báo cáo này=False; khóa=['car_report', 'ncr_report']
- xb_project_audit `project/xb_project_audit/models/project_audit_ncr_report.py:222` (project.audit.ncr) nhánh=không; khớp báo cáo này=False; khóa=['car_report', 'ncr_report']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: ['ncr_report']; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 5
- Không thấy trường thiếu.
