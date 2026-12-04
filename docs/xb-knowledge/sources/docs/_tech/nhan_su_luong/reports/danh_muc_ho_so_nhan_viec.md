# Hồ sơ kỹ thuật: Danh mục hồ sơ nhận việc

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `e7d8153bceef6dbfc5c302372069e1fe`). Không chép code.

- report_id: `cc1_hcm_recruitment:action_print_cc1_danh_muc_ho_so_nhan_viec`; loại: In chứng từ; model/xmlid: `cc1_hcm_recruitment.action_print_cc1_danh_muc_ho_so_nhan_viec`
- Tài liệu người dùng: `nhan_su_luong/reports/danh_muc_ho_so_nhan_viec.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_hcm_recruitment` | có | có | cc1/cc1_hcm_recruitment/data/ir_actions_report.xml record cc1_hcm_recruitment.action_print_cc1_danh_muc_ho_so_nhan_viec |

## 2. Điểm vào


## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `cc1/cc1_hcm_recruitment/data/ir_actions_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_hcm_recruitment:action_print_cc1_danh_muc_ho_so_nhan_viec

- Model: `hr.applicant`; report_type: `controller`; report_name: `cc1_danh_muc_ho_so_nhan_viec`; output_file: `pdf`
- print_report_name: `'[%s] Danh mục hồ sơ nhận việc' % (object.partner_name or 'N/A')`
- Lớp action: cc1_hcm_recruitment (cc1/cc1_hcm_recruitment/data/ir_actions_report.xml)
- File mẫu: `cc1/cc1_hcm_recruitment/templates/ods/008_CC1_DANH_MUC_HO_SO_NHAN_VIEC.ods`

## Bảng cột theo vòng lặp

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|

## Nhãn tĩnh

DANH MỤC HỒ SƠ KHI NHẬN VIỆC, Anh/Chị vui lòng hoàn tất hồ sơ chậm nhất trong vòng 1 tuần kể từ ngày nhận việc, Giấy tờ, Loại giấy tờ, Số lượng, Ghi chú, STT, Giấy tờ, Đối tượng áp dụng, Loại giấy tờ, Số lượng, Ghi chú, 1, CV cá nhân, All, Bản giấy, 01, 2, Thông tin ứng viên, All, Bản giấy, 01, Theo mẫu Công ty, 3, Sơ yếu lý lịch (có dán ảnh phông trắng/xanh cỡ 4x6 cm), All, Bản giấy, 01, Có xác nhận của cơ quan có thẩm quyền., 4, Giấy khám sức khỏe, All, Bản giấy, 01, - Bản gốc- Còn hiệu lực (trong vòng 6 tháng tính đến ngày nhận việc), 5, CCCD/ Hộ chiếu, All, Bản giấy, 03, Bản sao có công chứng, 6, Bằng cấp/ Chứng chỉ, All, Bản giấy, 01, Bản sao có công chứng, 7, Hình ảnh cá nhân, All, Bản mềm/ Điện tử, 01, Bản mềm qua zalo/ email, Hình 4 x 6, 02, 8, Giấy đăng ký kết hôn, All, Bản giấy, 01, Bản sao có công chứng, 9, Lý lịch tư pháp, 1. Cấp P trở lên 2. Nhân viên lái xe, Bản giấy, 01, 1. Bản gốc2. Bổ sung chậm nhất trong 30 ngày, kể từ ngày nhận việc, 10, Giấy phép lái xe, Nhân viên lái xe, Bản giấy/File PDF, 01, Bản sao có công chứng, 11, Thông tin tín dụng khách hàng vay cá nhân (CIC), Cấp M trở lên, Bản giấy/File PDF, 01, 1. Bản giấy / File PDF2. Bổ sung chậm nhất trong 30 ngày, kể từ ngày nhận việc

## Điều kiện (if)

## custom_report()
- cc1_hcm_recruitment `cc1/cc1_hcm_recruitment/models/hr_applicant.py:1211` (hr.applicant) nhánh=['cc1_thay_doi_tinh_trang_nhan_su', 'cc1_thu_moi_nhan_viec']; khớp báo cáo này=False; khóa=['company', 'company_contact', 'contract', 'hr_department_legal_name', 'hr_department_legal_name_short', 'management_info', 'probation', 'probation_info', 'salary_bracket', 'salary_gap']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 0
- Không thấy trường thiếu.
