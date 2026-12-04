# Hồ sơ kỹ thuật: Bảng mô tả công việc

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `e7d8153bceef6dbfc5c302372069e1fe`). Không chép code.

- report_id: `cc1_hcm_recruitment:action_print_bang_mo_ta_cong_viec`; loại: In chứng từ; model/xmlid: `cc1_hcm_recruitment.action_print_bang_mo_ta_cong_viec`
- Tài liệu người dùng: `nhan_su_luong/reports/bang_mo_ta_cong_viec.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_hcm_recruitment` | có | có | cc1/cc1_hcm_recruitment/data/ir_actions_report.xml record cc1_hcm_recruitment.action_print_bang_mo_ta_cong_viec |

## 2. Điểm vào


## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `cc1/cc1_hcm_recruitment/data/ir_actions_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_hcm_recruitment:action_print_bang_mo_ta_cong_viec

- Model: `hr.recruitment.request`; report_type: `controller`; report_name: `bang_mo_ta_cong_viec`; output_file: `docx`
- print_report_name: `'[%s] Bảng mô tả công việc' % (object.job_id.name or 'N/A')`
- Lớp action: cc1_hcm_recruitment (cc1/cc1_hcm_recruitment/data/ir_actions_report.xml)
- File mẫu: `cc1/cc1_hcm_recruitment/templates/odt/002_CC1_MO_TA_CONG_VIEC.odt`

## Bảng cột theo vòng lặp

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Table1/1/2 | `data._object_.job_id.name or ''` |
| Table1/1/4 | `data._object_.level_id.name or ''` |
| Table1/2/2 | `data._object_.department_id.name or ''` |
| Table1/2/4 | `data._object_.work_location_id.name or ''` |
| Table1/3/2 | `data._object_.report_for_user_id.name or ''` |

## Nhãn tĩnh

Chức danh, Cấp bậc, Phòng/ ban, Địa điểm làm việc, Báo cáo trực tiếp cho, Báo cáo chức năng cho, Nhiệm vụ 1:, Nhiệm vụ 2:, Nhiệm vụ 3:, …, Chi tiết công việc, Tỉ trọng, 1., 2., 3., 4., Nội bộ (Các phòng ban nội bộ trong công ty?):, Bên ngoài (Các đối tác bên ngoài/ Các sở ban ngành?):, Người lập:, --------------------------------------------, Ký Tên:Ngày:, ------------------------------------------------------, Phê duyệt của Trưởng Phòng ban:, --------------------------------------------, Ký Tên:Ngày:, ------------------------------------------------------, Xác nhận của Nhân viên:, --------------------------------------------, Ký Tên:Ngày:, ------------------------------------------------------, NHIỆM VỤ CHÍNH, CHI TIẾT CÔNG VIỆC, MỐI QUAN HỆ TRONG CÔNG VIỆC, YÊU CẦU:, Kiến thức, Kinh nghiệm, Kỹ năng chuyên môn, Kỹ năng mềm, Yêu cầu khác (nếu có)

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
