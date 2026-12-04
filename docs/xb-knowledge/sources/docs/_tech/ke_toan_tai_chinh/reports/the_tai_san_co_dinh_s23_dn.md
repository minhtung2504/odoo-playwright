# Hồ sơ kỹ thuật: Thẻ Tài sản cố định (S23-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `8bd93e55ebc0db175dcbe6c129b325c8`). Không chép code.

- report_id: `l10n_vn_xb_account_reports_tt200:l10n_vn.s23dn.fixed.asset.card`; loại: Wizard (PDF/Excel); model/xmlid: `l10n_vn.s23dn.fixed.asset.card`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/the_tai_san_co_dinh_s23_dn_l10n_vn_xb_account_reports_tt200.ollama.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports_tt200` | có | có | pms-scm-frm/l10n_vn_xb_account_reports_tt200/wizards/l10n_vn_s23dn_fixed_asset_card.py:6 WizardL10nVnS23dnFixedAssetCard<br>pms-scm-frm/l10n_vn_xb_account_reports_tt200/wizards/l10n_vn_s23dn_fixed_asset_card_view.xml record l10n_vn_xb_account_reports_tt200.l10n_vn_s23dn_fixed_asset_card_action<br>pms-scm-frm/l10n_vn_xb_account_reports_tt200/wizards/l10n_vn_s23dn_fixed_asset_card_view.xml record l10n_vn_xb_account_reports_tt200.report_s23dn_fixed_asset_card_wizard_view |

## 2. Điểm vào

- Menu `l10n_vn_xb_account_reports_tt200.l10n_vn_s23dn_fixed_asset_card_menu`: Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Thẻ Tài sản cố định (S23-DN) (nhóm `account.group_account_user,account.group_account_manager`)
- actions: `l10n_vn_xb_account_reports_tt200.l10n_vn_s23dn_fixed_asset_card_action`

## 3. Bộ lọc

| Field | Nhãn VI | Kiểu | Mặc định (code) | Bắt buộc | Chỉ đọc | Ẩn khi | Khai báo |
|---|---|---|---|---|---|---|---|
| `date_from` | Từ ngày | Date | lambda self: fields.Date.today().replace(day=1, month=1) | 1 | - | - | pms-scm-frm/l10n_vn_xb_account_reports_tt200/wizards/l10n_vn_s23dn_fixed_asset_card.py:10 |
| `date_to` | Đến ngày | Date | lambda self: fields.Date.today() | 1 | - | - | pms-scm-frm/l10n_vn_xb_account_reports_tt200/wizards/l10n_vn_s23dn_fixed_asset_card.py:15 |
| `asset_ids` | Tài sản | Many2many | - | - | - | - | pms-scm-frm/l10n_vn_xb_account_reports_tt200/wizards/l10n_vn_s23dn_fixed_asset_card.py:20 |
| `company_id` | Công ty | Many2one | lambda self: self.env.company | - | - | - | pms-scm-frm/l10n_vn_xb_account_reports_tt200/wizards/l10n_vn_s23dn_fixed_asset_card.py:25 |

Khóa context theo lớp:

## 5. Cờ rủi ro (script)

`act_url`, `validate_date`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/wizards/l10n_vn_s23dn_fixed_asset_card.py`
- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/wizards/l10n_vn_s23dn_fixed_asset_card_view.xml`
