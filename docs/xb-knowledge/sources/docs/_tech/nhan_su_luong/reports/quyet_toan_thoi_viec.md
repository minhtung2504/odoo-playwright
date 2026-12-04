# Hồ sơ kỹ thuật: Quyết toán thôi việc

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `49bfa58b9f72dcdbcc6260d3eab16848`). Không chép code.

- report_id: `cc1_hcm_payslip_report:action_report_print_final_payslip_settlement`; loại: In chứng từ; model/xmlid: `cc1_hcm_payslip_report.action_report_print_final_payslip_settlement`
- Tài liệu người dùng: `nhan_su_luong/reports/quyet_toan_thoi_viec.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_hcm_payslip_report` | có | có | cc1/cc1_hcm_payslip_report/report/hr_payroll_report.xml record cc1_hcm_payslip_report.action_report_print_final_payslip_settlement |

## 2. Điểm vào


## 6. File nguồn

- `cc1/cc1_hcm_payslip_report/report/hr_payroll_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_hcm_payslip_report:action_report_print_final_payslip_settlement

- Model: `hr.payslip`; report_type: `controller`; report_name: `hr_payslip_report_termination`; output_file: `pdf`
- print_report_name: `'%s' % (object.name)`
- Lớp action: cc1_hcm_payslip_report (cc1/cc1_hcm_payslip_report/report/hr_payroll_report.xml)
- File mẫu: `cc1/cc1_hcm_payslip_report/templates/payslip_report_termination.ods`

## Bảng cột theo vòng lặp

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/8/3 | `data['_object_'].employee_id.name or ''` |
| Sheet1/8/7 | `data['_tools_'].format_date(data['_object_'].employee_id.first_contract_date) or ''` |
| Sheet1/9/3 | `data['_object_'].employee_id.code or ''` |
| Sheet1/9/7 | `data['_tools_'].format_date(data['_object_']._get_date_of_termination()) or ''` |
| Sheet1/10/3 | `data['_object_'].employee_id.job_id.name or ''` |
| Sheet1/10/7 | `data['_object_'].employee_id.grade_id.code or ''` |
| Sheet1/11/3 | `data['_object_'].department_id.name or ''` |
| Sheet1/11/7 | `data['_tools_'].formatLang(data['_object_'].contract_ids and data['_object_'].contract_ids.sorted(lambda x: x.date_start, reverse=True)[0].wage or 0).replace('.', ',')[:-3]` |
| Sheet1/12/3 | `data['_object_'].department_id.parent_id.name or ''` |
| Sheet1/12/7 | `data['_object_'].date_from and data['_object_'].date_from.strftime('%m/%Y') or ''` |
| Sheet1/14/7 | `data['_object_'].calendar_working_days or 0` |
| Sheet1/15/7 | `data['_object_'].get_work_days_for_salary_calculation('old')` |
| Sheet1/16/7 | `data['_object_'].get_work_days_for_salary_calculation()` |
| Sheet1/17/7 | `data['_object_'].get_salary_by_code('rule', 'NCTTTC', 'quantity', no_format=True) or 0` |
| Sheet1/18/7 | `sum(data['_object_'].worked_days_line_ids.filtered(lambda r: r.code == 'LEAVE').mapped('number_of_days')) or 0` |
| Sheet1/21/4 | `data['salary_old']` |
| Sheet1/21/5 | `data['salary_current']` |
| Sheet1/21/7 | `data['_object_'].get_salary_by_code('rule', 'LTNC', 'total', no_format=True) or 0` |
| Sheet1/22/4 | `data['advantage_amounts'].get('HTNO_OLD', 0)` |
| Sheet1/22/5 | `data['advantage_amounts'].get('HTNO_CURRENT', 0)` |
| Sheet1/22/7 | `data['_object_'].get_salary_by_code('rule', 'TCNO_TT', 'total', no_format=True) or 0` |
| Sheet1/23/4 | `data['advantage_amounts'].get('PCTN_OLD', 0)` |
| Sheet1/23/5 | `data['advantage_amounts'].get('PCTN_CURRENT', 0)` |
| Sheet1/23/7 | `data['_object_'].get_salary_by_code('rule', 'PCTN_TT', 'total', no_format=True) or 0` |
| Sheet1/24/4 | `data['advantage_amounts'].get('PCKN_OLD', 0)` |
| Sheet1/24/5 | `data['advantage_amounts'].get('PCKN_CURRENT', 0)` |
| Sheet1/24/7 | `data['_object_'].get_salary_by_code('rule', 'PCKN_TT', 'total', no_format=True) or 0` |
| Sheet1/25/4 | `data['advantage_amounts'].get('HSNL_OLD', 0)` |
| Sheet1/25/5 | `data['advantage_amounts'].get('HSNL_CURRENT', 0)` |
| Sheet1/25/7 | `data['_object_'].get_salary_by_code('rule', 'TCHSNL_TT', 'total', no_format=True) or 0` |
| Sheet1/26/4 | `data['advantage_amounts'].get('PCCT_OLD', 0)` |
| Sheet1/26/5 | `data['advantage_amounts'].get('PCCT_CURRENT', 0)` |
| Sheet1/26/7 | `data['_object_'].get_salary_by_code('rule', 'TCCT_TT', 'total', no_format=True) or 0` |
| Sheet1/27/4 | `data['advantage_amounts'].get('HTC_OLD', 0)` |
| Sheet1/27/5 | `data['advantage_amounts'].get('HTC_CURRENT', 0)` |
| Sheet1/27/7 | `data['_object_'].get_salary_by_code('rule', 'TCCOM_TT', 'total', no_format=True) or 0` |
| Sheet1/28/4 | `data['advantage_amounts'].get('HTDT_OLD', 0)` |
| Sheet1/28/5 | `data['advantage_amounts'].get('HTDT_CURRENT', 0)` |
| Sheet1/28/7 | `data['_object_'].get_salary_by_code('rule', 'TCDT_TT', 'total', no_format=True) or 0` |
| Sheet1/29/4 | `data['advantage_amounts'].get('HTXX_OLD', 0)` |
| Sheet1/29/5 | `data['advantage_amounts'].get('HTXX_CURRENT', 0)` |
| Sheet1/29/7 | `sum(float(data['_object_'].get_salary_by_code('rule', code, 'total', no_format=True) or 0.0) for code in ['TCXX_TT', 'TCK_TT'])` |
| Sheet1/30/7 | `data['_object_'].get_salary_by_code('rule', 'TPCCD', 'total', no_format=True) or 0` |
| Sheet1/31/7 | `data['_object_'].get_salary_by_code('rule', 'LTC', 'total', no_format=True) or 0` |
| Sheet1/32/7 | `sum(float(data['_object_'].get_salary_by_code('rule', code, 'total', no_format=True) or 0.0) for code in ['TKPI', 'TDA'])` |
| Sheet1/33/7 | `data['_object_'].get_salary_by_code('rule', 'TTL', 'total', no_format=True) or 0` |
| Sheet1/34/7 | `data['_object_'].get_salary_by_code('rule', 'PLSN', 'total', no_format=True) or 0` |
| Sheet1/35/7 | `data['_object_'].get_salary_by_code('rule', 'TPS', 'total', no_format=True) or 0` |
| Sheet1/36/7 | `data['_object_'].get_salary_by_code('rule', 'CKPLK', 'total', no_format=True) or 0` |
| Sheet1/37/7 | `data['_object_'].get_salary_by_code('rule', 'NPCSD', 'total', no_format=True) or 0` |
| Sheet1/38/7 | `data['_object_'].get_salary_by_code('rule', 'TTP', 'total', no_format=True) or 0` |
| Sheet1/39/7 | `data['_object_'].get_salary_by_code('rule', 'TCTV', 'total', no_format=True) or 0` |
| Sheet1/40/7 | `data['_object_'].get_salary_by_code('rule', 'DCCT', 'total', no_format=True) or 0` |
| Sheet1/41/2 | `data['_object_'].note or '….'` |
| Sheet1/42/7 | `data['_object_'].get_salary_by_code('rule', 'TTN', 'total', no_format=True) or 0` |
| Sheet1/45/7 | `data['_object_'].employee_id.total_dependant or 0` |
| Sheet1/46/7 | `data['_object_'].get_salary_by_code('rule', 'THUE_TT', 'total', no_format=True) or 0` |
| Sheet1/47/7 | `data['_object_'].get_salary_by_code('rule', 'BHXH', 'total', no_format=True) or 0` |
| Sheet1/48/7 | `data['_object_'].get_salary_by_code('rule', 'BHYT', 'total', no_format=True) or 0` |
| Sheet1/49/7 | `data['_object_'].get_salary_by_code('rule', 'BHTN', 'total', no_format=True) or 0` |
| Sheet1/50/7 | `data['_object_'].get_salary_by_code('rule', 'DCBH', 'total', no_format=True) or 0` |
| Sheet1/51/7 | `data['_object_'].get_salary_by_code('rule', 'KPCD', 'total', no_format=True) or 0` |
| Sheet1/52/7 | `data['_object_'].get_salary_by_code('rule', 'BHSK_BHGD', 'total', no_format=True) or 0` |
| Sheet1/53/7 | `data['_object_'].get_salary_by_code('rule', 'QTT', 'total', no_format=True) or 0` |
| Sheet1/54/7 | `data['_object_'].get_salary_by_code('rule', 'TT_TU', 'total', no_format=True) or 0` |
| Sheet1/55/7 | `(data['_object_'].get_salary_by_code('rule', 'TKTNLD', 'total', no_format=True) or 0) - (sum((data['_object_'].get_salary_by_code('rule', code, 'total', no_format=True) or 0) for code in ['QTT', 'TT_TU', 'BHSK_BHGD']))` |
| Sheet1/57/7 | `data['_object_'].get_salary_by_code('rule', 'TNTL', 'total', no_format=True) or 0` |
| Sheet1/75/1 | `data['_object_'].employee_id.name or ''` |

## Nhãn tĩnh

Logo, QUYẾT TOÁN THÔI VIỆC, Họ và tên Nhân viên, :, Ngày vào Công ty, :, Mã số Nhân viên, :, Ngày nghỉ việc, :, Chức danh, :, Ký hiệu cấp bậc, :, Phòng Ban, :, Lương cơ bản hiện tại (VNĐ), :, Khối, :, Kỳ lương, :, Thư này nhằm thông báo với Anh/ Chị khoản thanh toán cuối cùng của Anh/ Chị với Tổng Công Ty Xây Dựng Số 1 như sau:, Thông tin ngày làm việc, Số ngày công chuẩn:, Số ngày công áp dụng tính lương và các khoản phụ cấp/trợ cấp khác theo mức lương thử việc/ cũ:, Số ngày công áp dụng tính lương và các khoản phụ cấp/trợ cấp khác theo mức lương chính thức/ hiện tại:, Số ngày công tính trợ cấp tiền cơm:, Số ngày phép đã sử dụng trong tháng:, Thu nhập, Mức thử việc/ cũ, Mức chính thức/ hiện tại, Thành tiền (VNĐ), Lương cơ bản thực tế, Trợ cấp nhà ở, Phụ cấp trách nhiệm, Phụ cấp kiêm nhiệm, Trợ cấp Hồ sơ năng lực, Trợ cấp Công trình, Trợ cấp cơm, Trợ cấp điện thoại, Trợ cấp xăng xe/ đi lại/Trợ cấp khác, Tiền ca đêm, Tiền tăng ca, Thưởng KPI, thưởng hiệu quả dự án, Tiền thưởng lễ, Tiền mừng sinh nhật/ hiếu hỷ/ ma chay, Thưởng khác, Các khoản phúc lợi khác, Số ngày phép còn lại trong năm hiện hành, Tiền phép còn lại, Trợ cấp thôi việc (hỗ trợ đặc biệt từ công ty), Các khoản điều chỉnh chịu thuế, CỘNG (1), Khấu trừ, Số lượng NPT, Thuế Thu nhập cá nhân, Bảo hiểm xã hội, Bảo hiểm y tế, Bảo hiểm thất nghiệp, Truy thu tiền BHXH,BHYT,BHTN, Đoàn phí, Bảo hiểm sức khỏe người thân, Quyết toán thuế (+/-), Khoản tạm ứng (+/-), CỘNG (2), THỰC NHẬN = CỘNG (1) - CỘNG (2), Chuẩn bị bởi, Kiểm tra bởi, Phê duyệt bởi, Giang Lệ Quỳnh, Nguyễn Hoài Phong, Nguyễn Thị Bảo Trân, Ngày . . . / . . . / . . . ., Ngày . . . / . . . / . . . . . ., Ngày . . . / . . . / . . . . . ., Tôi đã đọc, hiểu và hoàn toàn đồng ý số tiền thực nhận nêu trên., Chữ ký của nhân viên, (ghi rõ họ tên), Ngày . . . / . . . / . . . . . ., CC1 2022. All rights reserved. Powered by XBOSS

## Điều kiện (if)

## custom_report()
- cc1_hcm_payslip_report `cc1/cc1_hcm_payslip_report/models/hr_payslip.py:53` (hr.payslip) nhánh=['hr_payslip_report', 'hr_payslip_report_termination']; khớp báo cáo này=True; khóa=['advantage_amounts', 'salary_current', 'salary_old']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: ['advantage_amounts', 'salary_current', 'salary_old']; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 18
- Không thấy trường thiếu.
