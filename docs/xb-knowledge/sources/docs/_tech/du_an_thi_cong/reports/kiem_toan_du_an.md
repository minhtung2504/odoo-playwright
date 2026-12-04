# Hồ sơ kỹ thuật: Kiểm toán dự án

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `2abd8a3253515b9507496162e19f8354`). Không chép code.

- report_id: `xb_project_audit:project_audit_action_report`; loại: In chứng từ; model/xmlid: `xb_project_audit.project_audit_action_report`
- Tài liệu người dùng: `du_an_thi_cong/reports/kiem_toan_du_an.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_project_audit` | có | có | project/xb_project_audit/reports/project_audit_report.xml record xb_project_audit.project_audit_action_report |
| `cc1_project_audit` | có | có | cc1/cc1_project_audit/data/ir_attachment_data.xml record xb_project_audit.project_audit_action_report |
| `hotfix_project_audit_report` | không | có | hotfix/hotfix_project_audit_report/data/report_templates.xml record xb_project_audit.project_audit_action_report |

## 2. Điểm vào


## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `cc1/cc1_project_audit/data/ir_attachment_data.xml`
- `project/xb_project_audit/reports/project_audit_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: xb_project_audit:project_audit_action_report

- Model: `project.audit`; report_type: `controller`; report_name: `project_audit_docx`; output_file: `pdf`
- print_report_name: `'Project Audit Report-%s' % (object.name or '')`
- Lớp action: hotfix_project_audit_report (hotfix/hotfix_project_audit_report/data/report_templates.xml); xb_project_audit (project/xb_project_audit/reports/project_audit_report.xml); cc1_project_audit (cc1/cc1_project_audit/data/ir_attachment_data.xml)
- File mẫu: `cc1/cc1_project_audit/templates/project_audit_template.odt`

## Bảng cột theo vòng lặp

Vòng lặp `index, line in enumerate(data['scope_groups'])` (sheet Table6, hàng thân 3)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Phạm vi đánh giá | `'Kiểm tra tuân thủ hệ thống quản lý chất lượng' if index == 0 else ''` |
| 2 | Áp dụng | `'Phần ' + str(index + 1)` |
| 4 | Phạm vi/vị trí | `line.name or ''` |

Vòng lặp `i, l in enumerate(line.lines)` (sheet Table6, hàng thân 5)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 3 | STT | `str(i + 1)` |
| 4 | Phạm vi/vị trí | `l or ''` |

Vòng lặp `index, line in enumerate(list(data['_object_'].compliance_line_ids.filtered(lambda c: c.quality_assessment == 'ncr')) + list(data['_object_'].onsite_line_ids.filtered(lambda o: o.quality_assessment == 'ncr')))` (sheet Table4, hàng thân 3)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | STT | `str(index + 1)` |
| 2 | Sự không phù hợp | `line.audit_error_name or ''` |
| 3 | Diễn giải (nếu có) | `format_multiline(data['_tools_']['html2plaintext'](line.description or ''))` |

Vòng lặp `index, line in enumerate(list(data['_object_'].compliance_line_ids.filtered(lambda c: c.quality_assessment == 'correction')) + list(data['_object_'].onsite_line_ids.filtered(lambda o: o.quality_assessment == 'correction')))` (sheet CAR_TABLE, hàng thân 3)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | STT | `str(index + 1)` |
| 2 | Yêu cầu khắc phục | `line.audit_error_name or ''` |
| 3 | Diễn giải (nếu có) | `format_multiline(data['_tools_']['html2plaintext'](line.description or ''))` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Table6/3/1 | `'Kiểm tra tuân thủ hệ thống quản lý chất lượng' if index == 0 else ''` |
| Table6/3/2 | `'Phần ' + str(index + 1)` |
| Table6/3/4 | `line.name or ''` |
| Table6/5/3 | `str(i + 1)` |
| Table6/5/4 | `l or ''` |
| Table7/1/2 | `data['scope']['site']` |
| Table2/2/1 | `line.name or ''` |
| Table2/2/3 | `str(index + 1) + '. ' + (line.name or '') ; line.construction_item_group_id.name ; line.construction_item_id.name ; line.audit_error_name ; format_multiline(data['_tools_']['html2plaintext'](line.audit_error_description or '')) ; format_multiline(data['_tools_']['html2plaintext'](line.description or '')) ; format_multiline(data['_tools_']['html2plaintext'](line.recommendation or ''))` |
| Table2/3/3 | `str(index + 1) + '. ' + (line.name or '') ; line.construction_item_id.name or '' ; line.audit_error_id.code or '' ; line.audit_error_name or '' ; line.construction_item_group_id.name ; line.construction_item_id.name ; line.audit_error_name ; format_multiline(data['_tools_']['html2plaintext'](line.audit_error_description or '')) ; format_multiline(data['_tools_']['html2plaintext'](line.description or '')) ; format_multiline(data['_tools_']['html2plaintext'](line.recommendation or ''))` |
| Table4/3/1 | `str(index + 1)` |
| Table4/3/2 | `line.audit_error_name or ''` |
| Table4/3/3 | `format_multiline(data['_tools_']['html2plaintext'](line.description or ''))` |
| CAR_TABLE/3/1 | `str(index + 1)` |
| CAR_TABLE/3/2 | `line.audit_error_name or ''` |
| CAR_TABLE/3/3 | `format_multiline(data['_tools_']['html2plaintext'](line.description or ''))` |
| Table3/1/1 | `data['signers']['bch']` |
| Table3/1/2 | `data['signers']['qlcl']` |
| p/5/0 | `data['_object_'].start_date.strftime('%d/%m/%Y') if data['_object_'].start_date else 'DD/MM/YYYY' ; data['_object_'].end_date.strftime('%d/%m/%Y') if data['_object_'].end_date else 'DD/MM/YYYY' ; (data['_object_'].project_id.name or '').upper()` |
| p/6/0 | `data['_object_'].start_date.strftime('%d/%m/%Y') if data['_object_'].start_date else 'DD/MM/YYYY' ; data['_object_'].end_date.strftime('%d/%m/%Y') if data['_object_'].end_date else 'DD/MM/YYYY'` |
| p/13/0 | `data['_object_'].audit_department_id.name or ''` |
| p/15/0 | `auditor.manager_id.name or '..........'` |
| p/16/0 | `auditor.manager_id.job_id.name or '..........'` |
| p/20/0 | `b.name or '..........'` |
| p/21/0 | `b.employee_id.job_id.name or '..........'` |
| p/27/0 | `'2.' + str(index+1) ; compliance.name or ''` |
| p/28/0 | `data['_object_']._report_quality_label(compliance)` |
| p/30/0 | `format_multiline(data['_tools_']['html2plaintext'](compliance.description or ''))` |
| p/35/0 | `format_multiline(data['_tools_']['html2plaintext'](compliance.recommendation or ''))` |
| p/39/0 | `format_multiline(data['_tools_']['html2plaintext'](data['_object_'].conclusion or ''))` |
| p/43/0 | `format_multiline(data['_tools_']['html2plaintext'](data['_object_'].general_recommendation or ''))` |

## Nhãn tĩnh

Phạm vi đánh giá, Áp dụng, STT, Phạm vi/vị trí, ☒, Kiểm tra chất lượng thi công trên công trường, 1, Công trường phạm vi của CC1, ☐, 2, Vị trí/Khu vực, Chất lượng, Diễn giải, Đảm bảo, Không đảm bảo, STT, Sự không phù hợp, Diễn giải (nếu có), STT, Yêu cầu khắc phục, Diễn giải (nếu có), BÁO CÁO KIỂM TRA, ĐÁNH GIÁ CHẤT LƯỢNG DỰ ÁN, NỘI DUNG BÁO CÁO:, 1- BIÊN BẢN KIỂM TRA, ĐÁNH GIÁ CHẤT LƯỢNG DỰ ÁN, 2- BÁO CÁO HÌNH ẢNH, 3- BÁO CÁO SỰ KHÔNG PHÙ HỢP – NCR (NẾU CÓ), BIÊN BẢN KIỂM TRA, ĐÁNH GIÁ CHẤT LƯỢNG DỰ ÁN, I. Thành phần tham gia, 2. Đại diện Ban chỉ huy công trường, II. Nội dung đánh giá, 1. Công tác lấy mẫu, 2. Kiểm tra tuân thủ hệ thống quản lý chất lượng, Mô tả:, Đề xuất:, 3. Kiểm tra chất lượng thi công trên công trường, III. Kết quả đánh giá, 3. Sự không phù hợp (NCR), 4. Yêu cầu khắc phục (CAR), IV. Kiến nghị của Phòng QLCL, …, ngày … tháng … năm 20…

## Điều kiện (if)

## custom_report()
- cc1_project_audit `cc1/cc1_project_audit/models/project_audit_report.py:7` (project.audit) nhánh=không; khớp báo cáo này=False; khóa=['bch', 'qlcl', 'scope', 'scope_groups', 'scope_lines', 'signers']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: ['scope', 'scope_groups', 'scope_lines', 'signers']; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {"auditor in data['_object_'].audit_department_id.department_ids": 'hr.department', "b in data['_object_'].bod_representative_ids": 'res.users'}
- Số chuỗi đã dò: 11
- Không thấy trường thiếu.
