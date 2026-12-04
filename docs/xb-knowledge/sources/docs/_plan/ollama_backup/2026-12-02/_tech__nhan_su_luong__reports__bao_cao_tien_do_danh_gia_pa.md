# Hồ sơ kỹ thuật: Báo cáo tiến độ đánh giá PA

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `0fc1cc453d3cfdf50f9f5359c69ce31d`). Không chép code.

- report_id: `cc1_pa:action_report_print_pa_progress_report`; loại: In chứng từ; model/xmlid: `cc1_pa.action_report_print_pa_progress_report`
- Tài liệu người dùng: `nhan_su_luong/reports/bao_cao_tien_do_danh_gia_pa_cc1_pa.ollama.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_pa` | có | có | cc1/cc1_pa/data/ir_actions_report.xml record cc1_pa.action_report_print_pa_progress_report |

## 2. Điểm vào


## 6. File nguồn

- `cc1/cc1_pa/data/ir_actions_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_pa:action_report_print_pa_progress_report

- Model: `hr.appraisal`; report_type: `controller`; report_name: `pa_progress_report`; output_file: `xlsx`
- print_report_name: `'PA Progress Report'`
- Lớp action: cc1_pa (cc1/cc1_pa/data/ir_actions_report.xml)
- File mẫu: `cc1/cc1_pa/templates/pa_progress_report_template.ods`

## Bảng cột theo vòng lặp

Vòng lặp `idx, department in enumerate(data['_object_'].mapped('department_id').sorted('name'))` (sheet Tổng hợp, hàng thân 8)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | STT | `idx + 1` |
| 2 | KHỐI | `department.parent_id.name or ''` |
| 3 | PHÒNG/ BAN / Tổng cộng | `department.name or ''` |
| 4 | Số lượng nhân sự cần thực hiện PA / 0 | `data['_object_'].search_count([('department_id', '=', department.id)])` |
| 5 | CÁ NHÂN TỰ ĐÁNH GIÁ / Đã thực hiện / 0 | `data['_object_'].search_count([('department_id', '=', department.id), ('state', 'in', ['submitted', 'confirmed', 'done'])])` |
| 6 | CÁ NHÂN TỰ ĐÁNH GIÁ / Chưa thực hiện / 0 | `data['_object_'].search_count([('department_id', '=', department.id), ('state', 'not in', ['submitted', 'confirmed', 'done'])])` |
| 8 | QUẢN LÝ CẤP N PHÊ DUYỆT / Đã thực hiện / 0 | `data['_object_'].search_count([('department_id', '=', department.id), ('state', 'in', ['confirmed', 'done'])])` |
| 9 | QUẢN LÝ CẤP N PHÊ DUYỆT / Chưa thực hiện / 0 | `data['_object_'].search_count([('department_id', '=', department.id), ('state', 'not in', ['confirmed', 'done'])])` |
| 11 | QUẢN LÝ CẤP N+1 PHÊ DUYỆT / Đã thực hiện / 0 | `data['_object_'].search_count([('department_id', '=', department.id), ('state', '=', 'done')])` |
| 12 | QUẢN LÝ CẤP N+1 PHÊ DUYỆT / Chưa thực hiện / 0 | `data['_object_'].search_count([('department_id', '=', department.id), ('state', '!=', 'done')])` |

Vòng lặp `idx, pa in enumerate(data['_object_'])` (sheet Báo cáo tiến độ PA 2024, hàng thân 3)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Stt | `idx + 1` |
| 2 | MSNV | `pa.employee_id.code or ''` |
| 3 | Họ và tên | `pa.employee_id.name or ''` |
| 4 | Khối | `pa.department_id.parent_id.name or ''` |
| 5 | Phòng ban | `pa.department_id.name or ''` |
| 6 | Chức danh | `pa.employee_id.job_id.name or ''` |
| 7 | Cấp bậc | `pa.employee_id.grade_id.name or ''` |
| 8 | Ký hiệu cấp bậc | `pa.employee_id.grade_id.code or ''` |
| 9 | Ngày vào công ty | `data['_tools_'].format_date(pa.employee_id.first_contract_date) or ''` |
| 10 | Ngày bắt đầu HĐLĐ | `data['_tools_'].format_date(pa.employee_id.first_non_trial_contract_date) or ''` |
| 14 | Cá nhân tự đánh giá | `pa.state in ['submitted', 'confirmed', 'done'] and 'Hoàn thành' or 'Chưa hoàn thành'` |
| 15 | Cấp N đánh giá | `pa.state in ['confirmed', 'done'] and 'Hoàn thành' or 'Chưa hoàn thành'` |
| 16 | Cấp N+1 phê duyệt | `pa.state == 'done' and 'Hoàn thành' or 'Chưa hoàn thành'` |
| 17 | Tên cấp N | `pa.manager_ids and pa.manager_ids[0].name or ''` |
| 18 | Tên cấp N+1 | `pa.indirect_manager_id.name or ''` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Tổng hợp/2/3 | `data['_tools_'].format_datetime(data['_object_']._fields['create_date'].now())` |
| Tổng hợp/8/1 | `idx + 1` |
| Tổng hợp/8/2 | `department.parent_id.name or ''` |
| Tổng hợp/8/3 | `department.name or ''` |
| Tổng hợp/8/4 | `data['_object_'].search_count([('department_id', '=', department.id)])` |
| Tổng hợp/8/5 | `data['_object_'].search_count([('department_id', '=', department.id), ('state', 'in', ['submitted', 'confirmed', 'done'])])` |
| Tổng hợp/8/6 | `data['_object_'].search_count([('department_id', '=', department.id), ('state', 'not in', ['submitted', 'confirmed', 'done'])])` |
| Tổng hợp/8/8 | `data['_object_'].search_count([('department_id', '=', department.id), ('state', 'in', ['confirmed', 'done'])])` |
| Tổng hợp/8/9 | `data['_object_'].search_count([('department_id', '=', department.id), ('state', 'not in', ['confirmed', 'done'])])` |
| Tổng hợp/8/11 | `data['_object_'].search_count([('department_id', '=', department.id), ('state', '=', 'done')])` |
| Tổng hợp/8/12 | `data['_object_'].search_count([('department_id', '=', department.id), ('state', '!=', 'done')])` |
| Báo cáo tiến độ PA 2024/3/1 | `idx + 1` |
| Báo cáo tiến độ PA 2024/3/2 | `pa.employee_id.code or ''` |
| Báo cáo tiến độ PA 2024/3/3 | `pa.employee_id.name or ''` |
| Báo cáo tiến độ PA 2024/3/4 | `pa.department_id.parent_id.name or ''` |
| Báo cáo tiến độ PA 2024/3/5 | `pa.department_id.name or ''` |
| Báo cáo tiến độ PA 2024/3/6 | `pa.employee_id.job_id.name or ''` |
| Báo cáo tiến độ PA 2024/3/7 | `pa.employee_id.grade_id.name or ''` |
| Báo cáo tiến độ PA 2024/3/8 | `pa.employee_id.grade_id.code or ''` |
| Báo cáo tiến độ PA 2024/3/9 | `data['_tools_'].format_date(pa.employee_id.first_contract_date) or ''` |
| Báo cáo tiến độ PA 2024/3/10 | `data['_tools_'].format_date(pa.employee_id.first_non_trial_contract_date) or ''` |
| Báo cáo tiến độ PA 2024/3/14 | `pa.state in ['submitted', 'confirmed', 'done'] and 'Hoàn thành' or 'Chưa hoàn thành'` |
| Báo cáo tiến độ PA 2024/3/15 | `pa.state in ['confirmed', 'done'] and 'Hoàn thành' or 'Chưa hoàn thành'` |
| Báo cáo tiến độ PA 2024/3/16 | `pa.state == 'done' and 'Hoàn thành' or 'Chưa hoàn thành'` |
| Báo cáo tiến độ PA 2024/3/17 | `pa.manager_ids and pa.manager_ids[0].name or ''` |
| Báo cáo tiến độ PA 2024/3/18 | `pa.indirect_manager_id.name or ''` |

## Nhãn tĩnh

BÁO CÁO TIẾN ĐỘ ĐÁNH GIÁ PA, Thời gian xuất dữ liệu báo cáo:, STT, KHỐI, PHÒNG/ BAN, Số lượng nhân sự cần thực hiện PA, CÁ NHÂN TỰ ĐÁNH GIÁ, QUẢN LÝ CẤP N PHÊ DUYỆT, QUẢN LÝ CẤP N+1 PHÊ DUYỆT, Đã thực hiện, Chưa thực hiện, % hoàn thành, Đã thực hiện, Chưa thực hiện, % hoàn thành, Đã thực hiện, Chưa thực hiện, % hoàn thành, Tổng cộng, 0, 0, 0, 0, 0, 0, 0, #VALUE!, #VALUE!, #VALUE!, Stt, MSNV, Họ và tên, Khối, Phòng ban, Chức danh, Cấp bậc, Ký hiệu cấp bậc, Ngày vào công ty, Ngày bắt đầu HĐLĐ, Tình trạng nhân sự, Session, Online/OFFLINE, Cá nhân tự đánh giá, Cấp N đánh giá, Cấp N+1 phê duyệt, Tên cấp N, Tên cấp N+1, Ghi chú tình trạng

## Điều kiện (if)

## custom_report()
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 2
- Không thấy trường thiếu.
