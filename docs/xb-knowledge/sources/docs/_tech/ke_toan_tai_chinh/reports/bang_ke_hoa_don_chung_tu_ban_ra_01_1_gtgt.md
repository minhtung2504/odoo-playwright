# Hồ sơ kỹ thuật: Bảng kê hóa đơn, chứng từ bán ra (01 -1/GTGT)

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `50f049c6ae0f18d25fbac7f55f6d9b93`). Không chép code.

- report_id: `l10n_vn_xb_account_reports:l10n_vn.c119.01gtgt`; loại: Wizard (PDF/Excel); model/xmlid: `l10n_vn.c119.01gtgt`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/bang_ke_hoa_don_chung_tu_ban_ra_01_1_gtgt.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports` | có | có | pms-scm-frm/l10n_vn_xb_account_reports/data/account_c119_01gtgt_report_data.xml record l10n_vn_xb_account_reports.account_c119_01gtgt_report<br>pms-scm-frm/l10n_vn_xb_account_reports/models/account_c119_01gtgt.py:17 _get_customs_lines_c119_01gtgt<br>pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_c119_01gtgt.py:6 WizardL10nVn11901GTGT<br>pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_c119_01gtgt.xml record l10n_vn_xb_account_reports.account_common_report_c119_01gtgt_view<br>pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_c119_01gtgt.xml record l10n_vn_xb_account_reports.l10n_vn_c119_01gtgt_action |
| `cc1_account_tax_report` | có | có | pms-scm-frm/cc1_account_tax_report/data/account_c119_01gtgt_cc1_report_data.xml record cc1_account_tax_report.account_c119_01gtgt_cc1_report<br>pms-scm-frm/cc1_account_tax_report/wizards/l10n_vn_c119_01gtgt.py:8 WizardL10nVn11901GTGT<br>pms-scm-frm/cc1_account_tax_report/wizards/l10n_vn_c119_01gtgt.xml record cc1_account_tax_report.account_common_report_c119_01gtgt_view<br>pms-scm-frm/cc1_account_tax_report/wizards/l10n_vn_c119_01gtgt.xml view cc1_account_tax_report.account_common_report_c119_01gtgt_view |
| `hotfix_l10n_vn_xb_account_reports` | không | không | hotfix/hotfix_l10n_vn_xb_account_reports/wizards/l10n_vn_c119_01gtgt.py:6 WizardL10nVn11901GTGT |
| `hotfix_l10n_vn_xb_account_reports_10` | không | không | hotfix/hotfix_l10n_vn_xb_account_reports_10/wizards/l10n_vn_c119_01gtgt.py:6 WizardL10nVn11901GTGT |
| `hotfix_l10n_vn_xb_account_reports_6` | không | không | hotfix/hotfix_l10n_vn_xb_account_reports_6/wizards/l10n_vn_c119_01gtgt.py:6 WizardL10nVn11901GTGT |
| `hotfix_l10n_vn_xb_account_reports_7` | không | không | hotfix/hotfix_l10n_vn_xb_account_reports_7/wizards/l10n_vn_c119_01gtgt.py:6 WizardL10nVn11901GTGT<br>hotfix/hotfix_l10n_vn_xb_account_reports_7/wizards/l10n_vn_c119_01gtgt.xml record hotfix_l10n_vn_xb_account_reports_7.account_common_report_c119_01gtgt_view<br>hotfix/hotfix_l10n_vn_xb_account_reports_7/wizards/l10n_vn_c119_01gtgt.xml view hotfix_l10n_vn_xb_account_reports_7.account_common_report_c119_01gtgt_view |
| `hotfix_l10n_vn_xb_account_reports_2` | không | không | hotfix/hotfix_l10n_vn_xb_account_reports_2/wizards/l10n_vn_c119_01gtgt.py:6 WizardL10nVn11901GTGT |

## 2. Điểm vào

- Menu `l10n_vn_xb_account_reports.l10n_vn_c119_01gtgt_menu`: Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ bán ra (01 -1/GTGT) (nhóm `account.group_account_user`)
- actions: `l10n_vn_xb_account_reports.l10n_vn_c119_01gtgt_action`
- live_reports: `cc1_account_tax_report.account_c119_01gtgt_cc1_report`, `l10n_vn_xb_account_reports.account_c119_01gtgt_report`
- Excel: route `/invoice-declaration-sales/download/xlsx/<int:wizard_id>` (pms-scm-frm/l10n_vn_xb_account_reports/controllers/main.py)

## 3. Bộ lọc

| Field | Nhãn VI | Kiểu | Mặc định (code) | Bắt buộc | Chỉ đọc | Ẩn khi | Khai báo |
|---|---|---|---|---|---|---|---|
| `company_id` | Công ty | Many2one | lambda self: self.env.company | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/abstract_l10n_vn_c119_gtgt.py:16 |
| `date_from` | Từ ngày | Date | - | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/abstract_l10n_vn_c119_gtgt.py:17 |
| `date_to` | Đến ngày | Date | - | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/abstract_l10n_vn_c119_gtgt.py:18 |
| `type` | Kiểu | Selection | 'month' | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/abstract_l10n_vn_c119_gtgt.py:19 |
| `month` | Tháng | Selection | '1' | - | - | type == 'quarter' | pms-scm-frm/l10n_vn_xb_account_reports/wizards/abstract_l10n_vn_c119_gtgt.py:20 |
| `quarter` | Quý | Selection | 'I' | - | - | type == 'month' | pms-scm-frm/l10n_vn_xb_account_reports/wizards/abstract_l10n_vn_c119_gtgt.py:21 |
| `template_report` | Mẫu báo cáo | Selection | 'standard' | True | - | - | pms-scm-frm/cc1_account_tax_report/wizards/abstract_l10n_vn_c119_gtgt.py:6 |
| `group_by_ref` | Nhóm theo số hóa đơn | Boolean | True | - | - | - | hotfix/hotfix_l10n_vn_xb_account_reports_7/wizards/l10n_vn_c119_01gtgt.py:9 |

Khóa context theo lớp:

## 5. Cờ rủi ro (script)

`act_url`, `client_action`, `cr_execute`, `init_filter_options`, `validate_date`, `version_mismatch`

## 6. File nguồn

- `pms-scm-frm/cc1_account_tax_report/data/account_c119_01gtgt_cc1_report_data.xml`
- `pms-scm-frm/cc1_account_tax_report/wizards/l10n_vn_c119_01gtgt.py`
- `pms-scm-frm/cc1_account_tax_report/wizards/l10n_vn_c119_01gtgt.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports/data/account_c119_01gtgt_report_data.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports/models/account_c119_01gtgt.py`
- `pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_c119_01gtgt.py`
- `pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_c119_01gtgt.xml`
