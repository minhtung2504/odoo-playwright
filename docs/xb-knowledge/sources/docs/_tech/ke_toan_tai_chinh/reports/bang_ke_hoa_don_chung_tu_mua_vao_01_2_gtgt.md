# Hồ sơ kỹ thuật: Bảng kê hóa đơn, chứng từ mua vào (01 - 2/GTGT)

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `0c172aade981fe19d8ec823ebe488e75`). Không chép code.

- report_id: `l10n_vn_xb_account_reports:l10n_vn.c119.02gtgt`; loại: Wizard (PDF/Excel); model/xmlid: `l10n_vn.c119.02gtgt`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/bang_ke_hoa_don_chung_tu_mua_vao_01_2_gtgt.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports` | có | có | pms-scm-frm/l10n_vn_xb_account_reports/data/account_c119_02gtgt_report_data.xml record l10n_vn_xb_account_reports.account_c119_02gtgt_report<br>pms-scm-frm/l10n_vn_xb_account_reports/models/account_c119_02gtgt.py:10 _get_customs_lines_c119_02gtgt<br>pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_c119_02gtgt.py:9 WizardL10nVn11902GTGT<br>pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_c119_02gtgt.xml record l10n_vn_xb_account_reports.account_common_report_c119_02gtgt_view<br>pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_c119_02gtgt.xml record l10n_vn_xb_account_reports.l10n_vn_c119_02gtgt_action |
| `cc1_account_tax_report` | có | có | pms-scm-frm/cc1_account_tax_report/data/account_c119_02gtgt_cc1_report_data.xml record cc1_account_tax_report.account_c119_02gtgt_cc1_report<br>pms-scm-frm/cc1_account_tax_report/wizards/l10n_vn_c119_02gtgt.py:8 WizardL10nVn11902GTGT<br>pms-scm-frm/cc1_account_tax_report/wizards/l10n_vn_c119_02gtgt.xml record cc1_account_tax_report.account_common_report_c119_02gtgt_view<br>pms-scm-frm/cc1_account_tax_report/wizards/l10n_vn_c119_02gtgt.xml view cc1_account_tax_report.account_common_report_c119_02gtgt_view |
| `hotfix_l10n_vn_xb_account_reports` | không | không | hotfix/hotfix_l10n_vn_xb_account_reports/wizards/l10n_vn_c119_02gtgt.py:8 WizardL10nVn11902GTGT |
| `hotfix_l10n_vn_xb_account_reports_10` | không | không | hotfix/hotfix_l10n_vn_xb_account_reports_10/wizards/l10n_vn_c119_02gtgt.py:9 WizardL10nVn11902GTGT |
| `hotfix_l10n_vn_xb_account_reports_3` | không | không | hotfix/hotfix_l10n_vn_xb_account_reports_3/wizards/l10n_vn_c119_02gtgt.py:8 WizardL10nVn11902GTGT |
| `hotfix_l10n_vn_xb_account_reports_4` | không | không | hotfix/hotfix_l10n_vn_xb_account_reports_4/wizards/l10n_vn_c119_02gtgt.py:8 WizardL10nVn11902GTGT |
| `hotfix_l10n_vn_xb_account_reports_5` | không | không | hotfix/hotfix_l10n_vn_xb_account_reports_5/wizards/l10n_vn_c119_02gtgt.py:8 WizardL10nVn11902GTGT |
| `hotfix_l10n_vn_xb_account_reports_8` | không | không | hotfix/hotfix_l10n_vn_xb_account_reports_8/wizards/l10n_vn_c119_02gtgt.py:9 WizardL10nVn11902GTGT |
| `l10n_vn_xb_foreign_trade_account_reports` | không | không | pms-scm-frm/l10n_vn_xb_foreign_trade_account_reports/wizards/l10n_vn_c119_02gtgt.py:4 WizardL10nVn11902GTGT |
| `hrr4_account_reports` | không | không | pms-scm-frm/hrr4_account_reports/wizards/l10n_vn_c119_02gtgt.py:8 WizardL10nVn11902GTGT |
| `hotfix_hrr4_account_reports_2` | không | không | hotfix/hotfix_hrr4_account_reports_2/wizards/l10n_vn_c119_02gtgt.py:3 WizardL10nVn11902GTGT |
| `hotfix_hrr4_account_reports_3` | không | không | hotfix/hotfix_hrr4_account_reports_3/wizards/l10n_vn_c119_02gtgt.py:4 WizardL10nVn11902GTGT |
| `hotfix_hrr4_account_reports_4` | không | không | hotfix/hotfix_hrr4_account_reports_4/wizards/l10n_vn_c119_02gtgt.py:7 WizardL10nVn11902GTGT |
| `hotfix_hrr4_account_reports_5` | không | không | hotfix/hotfix_hrr4_account_reports_5/wizards/l10n_vn_c119_02gtgt.py:7 WizardL10nVn11902GTGT |

## 2. Điểm vào

- Menu `l10n_vn_xb_account_reports.l10n_vn_c119_02gtgt_menu`: Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ mua vào (01 - 2/GTGT) (nhóm `account.group_account_user`)
- actions: `l10n_vn_xb_account_reports.l10n_vn_c119_02gtgt_action`
- live_reports: `cc1_account_tax_report.account_c119_02gtgt_cc1_report`, `l10n_vn_xb_account_reports.account_c119_02gtgt_report`
- Excel: route `/invoice-declaration-sales/download/pdf/<int:wizard_id>` (pms-scm-frm/l10n_vn_xb_account_reports/controllers/main.py)

## 3. Bộ lọc

| Field | Nhãn VI | Kiểu | Mặc định (code) | Bắt buộc | Chỉ đọc | Ẩn khi | Khai báo |
|---|---|---|---|---|---|---|---|
| `company_id` | Công ty | Many2one | lambda self: self.env.company | True | - | 1 | pms-scm-frm/l10n_vn_xb_account_reports/wizards/abstract_l10n_vn_c119_gtgt.py:16 |
| `date_from` | Từ ngày | Date | - | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/abstract_l10n_vn_c119_gtgt.py:17 |
| `date_to` | Đến ngày | Date | - | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/abstract_l10n_vn_c119_gtgt.py:18 |
| `type` | Kiểu | Selection | 'month' | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/abstract_l10n_vn_c119_gtgt.py:19 |
| `month` | Tháng | Selection | '1' | - | - | type == 'quarter' | pms-scm-frm/l10n_vn_xb_account_reports/wizards/abstract_l10n_vn_c119_gtgt.py:20 |
| `quarter` | Quý | Selection | 'I' | - | - | type == 'month' | pms-scm-frm/l10n_vn_xb_account_reports/wizards/abstract_l10n_vn_c119_gtgt.py:21 |
| `analytic_account_ids` | Tài khoản phân tích | Many2many | - | - | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/abstract_l10n_vn_c119_gtgt.py:23 |
| `partner_ids` | Đối tác | Many2many | - | - | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/abstract_l10n_vn_c119_gtgt.py:29 |
| `template_report` | Mẫu báo cáo | Selection | 'standard' | True | - | - | pms-scm-frm/cc1_account_tax_report/wizards/abstract_l10n_vn_c119_gtgt.py:6 |

Khóa context theo lớp:

## 5. Cờ rủi ro (script)

`act_url`, `client_action`, `cr_execute`, `init_filter_options`, `validate_date`, `version_mismatch`

## 6. File nguồn

- `pms-scm-frm/cc1_account_tax_report/data/account_c119_02gtgt_cc1_report_data.xml`
- `pms-scm-frm/cc1_account_tax_report/wizards/l10n_vn_c119_02gtgt.py`
- `pms-scm-frm/cc1_account_tax_report/wizards/l10n_vn_c119_02gtgt.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports/data/account_c119_02gtgt_report_data.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports/models/account_c119_02gtgt.py`
- `pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_c119_02gtgt.py`
- `pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_c119_02gtgt.xml`
