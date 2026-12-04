# Hồ sơ kỹ thuật: Xuất Excel CAR

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `bc7966941fb9b879c950ba5debf9dacd`). Không chép code.

- report_id: `hotfix_project_audit_report:project_audit_car_xlsx_action_report`; loại: In chứng từ; model/xmlid: `hotfix_project_audit_report.project_audit_car_xlsx_action_report`
- Tài liệu người dùng: `du_an_thi_cong/reports/xuat_excel_car_hotfix_project_audit_report.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `hotfix_project_audit_report` | không | có | hotfix/hotfix_project_audit_report/data/report_templates.xml record hotfix_project_audit_report.project_audit_car_xlsx_action_report |

## 2. Điểm vào


## 6. File nguồn

- `hotfix/hotfix_project_audit_report/data/report_templates.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: hotfix_project_audit_report:project_audit_car_xlsx_action_report

- Model: `project.audit.ncr`; report_type: `controller`; report_name: `project_audit_car_xlsx`; output_file: `xlsx`
- print_report_name: `'CAR-%s' % (object.code or '')`
- Lớp action: hotfix_project_audit_report (hotfix/hotfix_project_audit_report/data/report_templates.xml)
- File mẫu: `hotfix/hotfix_project_audit_report/templates/project_audit_car_template.ods`

## Bảng cột theo vòng lặp

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Biên bản hiện trường/2/2 | `'TUÂN THỦ' if data['car_report']['category'] == 'compliance' else ('HIỆN TRƯỜNG' if data['car_report']['category'] == 'onsite' else '')` |
| Biên bản hiện trường/2/3 | `car_text` |
| Biên bản hiện trường/2/5 | `car_text` |
| Biên bản hiện trường/2/6 | `car_text ; car_text` |
| Biên bản hiện trường/2/7 | `car_text` |
| Biên bản hiện trường/2/8 | `car_text` |
| Biên bản hiện trường/3/5 | `car_text` |
| Biên bản hiện trường/4/5 | `car_text` |
| Biên bản hiện trường/5/5 | `car_text` |

## Nhãn tĩnh

STT, Hạng mục, Hình ảnh, Đánh giá, Kết quả, Thực trạng và kiến nghị, Hình ảnh khắc phục (nếu có), Mô tả, 1, Vị trí kiểm tra, Nhà thầu phụ, Đánh giá chất lượng, Ngày hoàn thành

## Điều kiện (if)

## custom_report()
- hotfix_project_audit_report `hotfix/hotfix_project_audit_report/models/project_audit_ncr.py:237` (project.audit.ncr) nhánh=không; khớp báo cáo này=False; khóa=['car_report', 'ncr_report']
- xb_project_audit `project/xb_project_audit/models/project_audit_ncr_report.py:222` (project.audit.ncr) nhánh=không; khớp báo cáo này=False; khóa=['car_report', 'ncr_report']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: ['car_report']; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 0
- Không thấy trường thiếu.
