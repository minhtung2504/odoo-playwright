# Hồ sơ kỹ thuật: In bảng lương nhân viên

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `ae1f024f7935f2a360e73094c9e1cad1`). Không chép code.

- report_id: `cc1_hcm_payslip_report:hr.payroll.report`; loại: Wizard (PDF/Excel); model/xmlid: `hr.payroll.report`
- Tài liệu người dùng: `nhan_su_luong/reports/in_bang_luong_nhan_vien.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_hcm_payslip_report` | có | có | cc1/cc1_hcm_payslip_report/report/hr_payroll_report.xml record cc1_hcm_payslip_report.action_report_template_payroll_report<br>cc1/cc1_hcm_payslip_report/report/hr_payroll_report.xml record cc1_hcm_payslip_report.action_report_template_payroll_report_via_bank<br>cc1/cc1_hcm_payslip_report/report/hr_payroll_report.xml record cc1_hcm_payslip_report.action_report_template_payroll_report_via_bank_without_dept<br>cc1/cc1_hcm_payslip_report/wizard/hr_payroll_report.py:7 HrPayrollReportWizard<br>cc1/cc1_hcm_payslip_report/wizard/hr_payroll_report.xml record cc1_hcm_payslip_report.hr_payroll_report_action<br>cc1/cc1_hcm_payslip_report/wizard/hr_payroll_report.xml record cc1_hcm_payslip_report.hr_payroll_report_view_form |
| `cc1_hcm_payslip_account_report` | có | có | cc1/cc1_hcm_payslip_account_report/report/hr_payroll_report.xml record cc1_hcm_payslip_account_report.action_report_template_salary_cost_summary_department<br>cc1/cc1_hcm_payslip_account_report/wizard/hr_payroll_report.py:5 HrPayrollReportWizard |
| `hrr4_hcm_payslip_report` | không | không | cc1/hrr4_hcm_payslip_report/data/hr_payroll_report.xml record hrr4_hcm_payslip_report.action_report_hrr4_bang_chi_luong_qua_ngan_hang<br>cc1/hrr4_hcm_payslip_report/data/hr_payroll_report.xml record hrr4_hcm_payslip_report.action_report_hrr4_bang_tinh_chi_tiet_ttncn<br>cc1/hrr4_hcm_payslip_report/data/hr_payroll_report.xml record hrr4_hcm_payslip_report.action_report_hrr4_bang_tong_hop_luong<br>cc1/hrr4_hcm_payslip_report/data/hr_payroll_report.xml record hrr4_hcm_payslip_report.action_report_hrr4_ds_chi_phi_cong_doan<br>cc1/hrr4_hcm_payslip_report/data/hr_payroll_report.xml record hrr4_hcm_payslip_report.action_report_hrr4_ds_nop_bhxh<br>cc1/hrr4_hcm_payslip_report/wizard/hr_payroll_report.py:5 HrPayrollReportWizard |

## 2. Điểm vào

- Menu `cc1_hcm_payslip_report.hr_payroll_report_menu_action_view`: Lương → Báo cáo → In bảng lương nhân viên (nhóm `-`)
- actions: `cc1_hcm_payslip_report.hr_payroll_report_action`
- parsers: `report.hr_salary_cost_summary_by_department`, `report.hr_employee_payroll_report`, `report.hr_employee_payroll_report_via_bank`, `report.hr_employee_payroll_report_via_bank_without_dept`, `report.hrr4_bang_tong_hop_luong`, `report.hrr4_bang_chi_luong_qua_ngan_hang`, `report.hrr4_bang_tinh_chi_tiet_ttncn`, `report.hrr4_ds_chi_phi_cong_doan`, `report.hrr4_ds_nop_bhxh`
- In: `cc1_hcm_payslip_account_report.action_report_template_salary_cost_summary_department` (controller, template `hr_salary_cost_summary_by_department`)
- In: `cc1_hcm_payslip_report.action_report_template_payroll_report` (controller, template `hr_employee_payroll_report`)
- In: `cc1_hcm_payslip_report.action_report_template_payroll_report_via_bank` (controller, template `hr_employee_payroll_report_via_bank`)
- In: `cc1_hcm_payslip_report.action_report_template_payroll_report_via_bank_without_dept` (controller, template `hr_employee_payroll_report_via_bank_without_dept`)
- In: `hrr4_hcm_payslip_report.action_report_hrr4_bang_tong_hop_luong` (controller, template `hrr4_bang_tong_hop_luong`)
- In: `hrr4_hcm_payslip_report.action_report_hrr4_bang_chi_luong_qua_ngan_hang` (controller, template `hrr4_bang_chi_luong_qua_ngan_hang`)
- In: `hrr4_hcm_payslip_report.action_report_hrr4_bang_tinh_chi_tiet_ttncn` (controller, template `hrr4_bang_tinh_chi_tiet_ttncn`)
- In: `hrr4_hcm_payslip_report.action_report_hrr4_ds_chi_phi_cong_doan` (controller, template `hrr4_ds_chi_phi_cong_doan`)
- In: `hrr4_hcm_payslip_report.action_report_hrr4_ds_nop_bhxh` (controller, template `hrr4_ds_nop_bhxh`)

## 3. Bộ lọc

| Field | Nhãn VI | Kiểu | Mặc định (code) | Bắt buộc | Chỉ đọc | Ẩn khi | Khai báo |
|---|---|---|---|---|---|---|---|
| `report_id` | Mẫu báo cáo | Many2one | - | - | False | 1 | cc1/cc1_hcm_payslip_report/wizard/hr_payroll_report.py:11 |
| `template_id` | Mẫu in | Many2one | - | 1 | - | - | cc1/cc1_hcm_payslip_report/wizard/hr_payroll_report.py:12 |
| `payroll_ids` | Bảng lương | Many2many | - | - | - | not use_payroll_mode | cc1/cc1_hcm_payslip_report/wizard/hr_payroll_report.py:13 |
| `payslip_ids` | Phiếu lương | Many2many | - | - | False | - | cc1/cc1_hcm_payslip_report/wizard/hr_payroll_report.py:14 |
| `department_ids` | Phòng ban | Many2many | - | - | - | - | cc1/cc1_hcm_payslip_report/wizard/hr_payroll_report.py:15 |
| `is_child_department_included` | Bao gồm phòng ban cấp dưới? | Boolean | True | - | - | - | cc1/cc1_hcm_payslip_report/wizard/hr_payroll_report.py:16 |
| `date_start` | Từ ngày | Date | - | 1 | False | - | cc1/cc1_hcm_payslip_report/wizard/hr_payroll_report.py:17 |
| `date_end` | Đến ngày | Date | - | 1 | False | - | cc1/cc1_hcm_payslip_report/wizard/hr_payroll_report.py:18 |
| `select_state` | Lọc trạng thái | Selection | "all" | 1 | salary_via_bank | - | cc1/cc1_hcm_payslip_report/wizard/hr_payroll_report.py:19 |
| `type_output` | Định dạng xuất | Selection | "xlsx" | 1 | - | - | cc1/cc1_hcm_payslip_report/wizard/hr_payroll_report.py:25 |
| `use_payroll_mode` | Dùng chế độ bảng lương | Boolean | False | - | - | 1 | cc1/cc1_hcm_payslip_report/wizard/hr_payroll_report.py:29 |
| `payment_method` | Phương thức thanh toán | Selection | - | - | salary_via_bank | - | cc1/cc1_hcm_payslip_report/wizard/hr_payroll_report.py:30 |
| `salary_via_bank` | Lương đi ngân hàng | Boolean | - | - | False | 1 | cc1/cc1_hcm_payslip_report/wizard/hr_payroll_report.py:31 |
| `bank_id` | Ngân hàng | Many2one | - | payment_method == 'bank' | - | payment_method != 'bank' | cc1/cc1_hcm_payslip_report/wizard/hr_payroll_report.py:32 |
| `company_id` | Công ty | Many2one | lambda self: self.env.company | True | - | 1 | cc1/cc1_hcm_payslip_report/wizard/hr_payroll_report.py:33 |

Khóa context theo lớp:

## 5. Cờ rủi ro (script)

`report_action`

## 6. File nguồn

- `cc1/cc1_hcm_payslip_account_report/report/hr_payroll_report.xml`
- `cc1/cc1_hcm_payslip_account_report/wizard/hr_payroll_report.py`
- `cc1/cc1_hcm_payslip_report/report/hr_payroll_report.xml`
- `cc1/cc1_hcm_payslip_report/wizard/hr_payroll_report.py`
- `cc1/cc1_hcm_payslip_report/wizard/hr_payroll_report.xml`
