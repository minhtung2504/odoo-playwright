# Hồ sơ kỹ thuật: Thẻ Kho (S12-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `36308176b63315835be3663d1b61f54a`). Không chép code.

- report_id: `l10n_vn_xb_stock_reports:wizard.l10n_vn.c200_s12dn`; loại: Wizard (PDF/Excel); model/xmlid: `wizard.l10n_vn.c200_s12dn`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/the_kho_s12_dn.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_stock_reports` | có | có | pms-scm-frm/l10n_vn_xb_stock_reports/report/report_c200_s12dn.py:9 ReportC200S12dn<br>pms-scm-frm/l10n_vn_xb_stock_reports/views/stock_report_view.xml record l10n_vn_xb_stock_reports.act_report_c200_s12dn<br>pms-scm-frm/l10n_vn_xb_stock_reports/wizard/l10n_vn_c200_s12dn.py:4 WizardL10nVnC200S12dn<br>pms-scm-frm/l10n_vn_xb_stock_reports/wizard/l10n_vn_c200_s12dn_views.xml record l10n_vn_xb_stock_reports.action_wizard_c200_s12dn<br>pms-scm-frm/l10n_vn_xb_stock_reports/wizard/l10n_vn_c200_s12dn_views.xml record l10n_vn_xb_stock_reports.xb_c200_s12dn_form |

## 2. Điểm vào

- Menu `l10n_vn_xb_stock_reports.menu_wizard_c200_s12dn`: Tồn kho → Báo cáo luật định Việt Nam → Thẻ Kho (S12-DN) (nhóm `stock.group_stock_manager`)
- Menu `l10n_vn_xb_stock_reports.menu_wizard_c200_s12dn_account`: Kế toán → Báo cáo → Báo cáo tồn kho → Thẻ Kho (S12-DN) (nhóm `account.group_account_user`)
- actions: `l10n_vn_xb_stock_reports.action_wizard_c200_s12dn`
- parsers: `report.l10n_vn_xb_stock_reports.report_c200_s12dn`
- In: `l10n_vn_xb_stock_reports.act_report_c200_s12dn` (qweb-pdf, template `l10n_vn_xb_stock_reports.report_c200_s12dn`)

## 3. Bộ lọc

| Field | Nhãn VI | Kiểu | Mặc định (code) | Bắt buộc | Chỉ đọc | Ẩn khi | Khai báo |
|---|---|---|---|---|---|---|---|
| `date_from` | Từ ngày | Datetime | _default_date_from | True | - | - | pms-scm-frm/xb_stock/wizard/wizard_stock_report_common.py:33 |
| `date_to` | Đến ngày | Datetime | _default_date_to | True | - | - | pms-scm-frm/xb_stock/wizard/wizard_stock_report_common.py:34 |
| `warehouse_id` | Kho hàng | Many2one | - | - | False | 1 | pms-scm-frm/xb_stock/wizard/wizard_stock_report_common.py:35 |
| `location_id` | Địa điểm Kho | Many2one | - | warehouse_id | False | not warehouse_id | pms-scm-frm/xb_stock/wizard/wizard_stock_report_common.py:38 |
| `company_id` | Công ty | Many2one | lambda self: self.env.company | True | - | 1 | pms-scm-frm/xb_stock/wizard/wizard_stock_report_common.py:42 |
| `report_has_fifo_costing_method` | Báo cáo có nhóm sản phẩm áp dụng phương pháp tính phí FIFO | Boolean | - | - | - | 1 | pms-scm-frm/xb_stock/wizard/wizard_stock_report_common.py:43 |
| `product_id` | Sản phẩm | Many2one | - | True | - | - | pms-scm-frm/l10n_vn_xb_stock_reports/wizard/l10n_vn_c200_s12dn.py:9 |
| `opening_date` | Ngày mở sổ | Date | - | - | - | 1 | pms-scm-frm/l10n_vn_xb_stock_reports/wizard/l10n_vn_c200_s12dn.py:13 |

Khóa context theo lớp:
- `xb_stock` pms-scm-frm/xb_stock/wizard/wizard_stock_report_common.py:152 (không gọi super): `company_id`, `date_from`, `date_to`, `warehouse_id`

## 4. Khóa dòng `_get_lines` theo lớp

- `l10n_vn_xb_stock_reports` pms-scm-frm/l10n_vn_xb_stock_reports/report/report_c200_s12dn.py:37 (viết lại, không gọi super): 

## 5. Cờ rủi ro (script)

`report_action`, `version_mismatch`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_stock_reports/report/report_c200_s12dn.py`
- `pms-scm-frm/l10n_vn_xb_stock_reports/views/stock_report_view.xml`
- `pms-scm-frm/l10n_vn_xb_stock_reports/wizard/l10n_vn_c200_s12dn.py`
- `pms-scm-frm/l10n_vn_xb_stock_reports/wizard/l10n_vn_c200_s12dn_views.xml`
