# Hồ sơ kỹ thuật: Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026)

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `55cc59e32edd68fc6e73476fa11e9ca1`). Không chép code.

- report_id: `l10n_vn_xb_account_reports_tt89:l10n_vn.c119.gtgt.tt89.sale`; loại: Wizard (PDF/Excel); model/xmlid: `l10n_vn.c119.gtgt.tt89.sale`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/bang_ke_hoa_don_chung_tu_ban_ra_01_gtgt_tt89_2026.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports_tt89` | có | có | pms-scm-frm/l10n_vn_xb_account_reports_tt89/wizards/l10n_vn_c119_gtgt_tt89_sale.py:10 WizardL10nVnC119GtgtTt89Sale<br>pms-scm-frm/l10n_vn_xb_account_reports_tt89/wizards/l10n_vn_c119_gtgt_tt89_sale.xml record l10n_vn_xb_account_reports_tt89.account_common_report_c119_gtgt_tt89_sale_view<br>pms-scm-frm/l10n_vn_xb_account_reports_tt89/wizards/l10n_vn_c119_gtgt_tt89_sale.xml record l10n_vn_xb_account_reports_tt89.l10n_vn_c119_gtgt_tt89_sale_action |
| `hotfix_l10n_vn_xb_account_reports_tt89_9` | có | không | hotfix/hotfix_l10n_vn_xb_account_reports_tt89_9/wizards/l10n_vn_c119_gtgt_tt89_sale.py:10 WizardL10nVnC119GtgtTt89Sale |

## 2. Điểm vào

- Menu `l10n_vn_xb_account_reports_tt89.l10n_vn_c119_gtgt_tt89_sale_menu`: Kế toán → Báo cáo → Báo cáo thuế → Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026) (nhóm `account.group_account_user`)
- actions: `l10n_vn_xb_account_reports_tt89.l10n_vn_c119_gtgt_tt89_sale_action`
- Excel: route `/invoice-declaration-sales-gtgt-tt89/download/xlsx/<int:wizard_id>` (pms-scm-frm/l10n_vn_xb_account_reports_tt89/controllers/main.py)

## 3. Bộ lọc

| Field | Nhãn VI | Kiểu | Mặc định (code) | Bắt buộc | Chỉ đọc | Ẩn khi | Khai báo |
|---|---|---|---|---|---|---|---|
| `company_id` | Công ty | Many2one | lambda self: self.env.company | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/abstract_l10n_vn_c119_gtgt.py:16 |
| `date_from` | Từ ngày | Date | - | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/abstract_l10n_vn_c119_gtgt.py:17 |
| `date_to` | Đến ngày | Date | - | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/abstract_l10n_vn_c119_gtgt.py:18 |
| `type` | Loại | Selection | 'month' | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/abstract_l10n_vn_c119_gtgt.py:19 |
| `month` | Tháng | Selection | '1' | - | - | type == 'quarter' | pms-scm-frm/l10n_vn_xb_account_reports/wizards/abstract_l10n_vn_c119_gtgt.py:20 |
| `quarter` | Quý | Selection | 'I' | - | - | type == 'month' | pms-scm-frm/l10n_vn_xb_account_reports/wizards/abstract_l10n_vn_c119_gtgt.py:21 |
| `group_by_ref` | Nhóm theo số hóa đơn | Boolean | True | - | - | - | pms-scm-frm/l10n_vn_xb_account_reports_tt89/wizards/l10n_vn_c119_gtgt_tt89_sale.py:15 |
| `option_filter_date` | Lọc theo loại ngày | Selection | 'accounting_date' | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports_tt89/wizards/l10n_vn_c119_gtgt_tt89_sale.py:16 |

Khóa context theo lớp:

## 5. Cờ rủi ro (script)

`act_url`, `cr_execute`, `validate_date`

## 6. File nguồn

- `hotfix/hotfix_l10n_vn_xb_account_reports_tt89_9/wizards/l10n_vn_c119_gtgt_tt89_sale.py`
- `pms-scm-frm/l10n_vn_xb_account_reports_tt89/wizards/l10n_vn_c119_gtgt_tt89_sale.py`
- `pms-scm-frm/l10n_vn_xb_account_reports_tt89/wizards/l10n_vn_c119_gtgt_tt89_sale.xml`
