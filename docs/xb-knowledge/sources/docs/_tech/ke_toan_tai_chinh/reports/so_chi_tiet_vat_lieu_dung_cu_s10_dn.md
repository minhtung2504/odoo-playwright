# Hồ sơ kỹ thuật: Sổ chi tiết vật liệu, dụng cụ (S10-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `3ff29f6f256fe4d65b6c51334b7ccc87`). Không chép code.

- report_id: `l10n_vn_xb_stock_reports:wizard.l10n_vn.c200_s10dn`; loại: Wizard (PDF/Excel); model/xmlid: `wizard.l10n_vn.c200_s10dn`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/so_chi_tiet_vat_lieu_dung_cu_s10_dn.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_stock_reports` | có | có | pms-scm-frm/l10n_vn_xb_stock_reports/report/report_c200_s10dn.py:9 ReportC200S10dn<br>pms-scm-frm/l10n_vn_xb_stock_reports/report/report_c99_s10dn.py:10 ReportC99S10dn<br>pms-scm-frm/l10n_vn_xb_stock_reports/views/stock_report_view.xml record l10n_vn_xb_stock_reports.act_report_c200_s10dn<br>pms-scm-frm/l10n_vn_xb_stock_reports/views/stock_report_view.xml record l10n_vn_xb_stock_reports.act_report_c99_s10dn<br>pms-scm-frm/l10n_vn_xb_stock_reports/wizard/l10n_vn_c200_s10dn.py:4 WizardL10nVnC200S10dn<br>pms-scm-frm/l10n_vn_xb_stock_reports/wizard/l10n_vn_c200_s10dn_views.xml record l10n_vn_xb_stock_reports.action_wizard_c200_s10dn<br>pms-scm-frm/l10n_vn_xb_stock_reports/wizard/l10n_vn_c200_s10dn_views.xml record l10n_vn_xb_stock_reports.xb_c200_s10dn_form |

## 2. Điểm vào

- Menu `l10n_vn_xb_stock_reports.menu_wizard_c200_s10dn`: Tồn kho → Báo cáo luật định Việt Nam → Sổ chi tiết vật liệu, dụng cụ (S10-DN) (nhóm `stock.group_stock_manager`)
- Menu `l10n_vn_xb_stock_reports.menu_wizard_c200_s10dn_account`: Kế toán → Báo cáo → Báo cáo tồn kho → Sổ chi tiết vật liệu, dụng cụ (S10-DN) (nhóm `account.group_account_user`)
- actions: `l10n_vn_xb_stock_reports.action_wizard_c200_s10dn`
- parsers: `report.l10n_vn_xb_stock_reports.report_c200_s10dn`, `report.l10n_vn_xb_stock_reports.report_c99_s10dn`
- In: `l10n_vn_xb_stock_reports.act_report_c200_s10dn` (qweb-pdf, template `l10n_vn_xb_stock_reports.report_c200_s10dn`)
- In: `l10n_vn_xb_stock_reports.act_report_c99_s10dn` (qweb-pdf, template `l10n_vn_xb_stock_reports.report_c99_s10dn`)

## 3. Bộ lọc

| Field | Nhãn VI | Kiểu | Mặc định (code) | Bắt buộc | Chỉ đọc | Ẩn khi | Khai báo |
|---|---|---|---|---|---|---|---|
| `date_from` | Từ ngày | Datetime | _default_date_from | True | - | - | pms-scm-frm/xb_stock/wizard/wizard_stock_report_common.py:33 |
| `date_to` | Đến ngày | Datetime | _default_date_to | True | - | - | pms-scm-frm/xb_stock/wizard/wizard_stock_report_common.py:34 |
| `warehouse_id` | Kho hàng | Many2one | - | - | False | 1 | pms-scm-frm/xb_stock/wizard/wizard_stock_report_common.py:35 |
| `location_id` | Địa điểm Kho | Many2one | - | warehouse_id | False | not warehouse_id | pms-scm-frm/xb_stock/wizard/wizard_stock_report_common.py:38 |
| `company_id` | Công ty | Many2one | lambda self: self.env.company | True | - | 1 | pms-scm-frm/xb_stock/wizard/wizard_stock_report_common.py:42 |
| `report_has_fifo_costing_method` | Báo cáo có nhóm sản phẩm áp dụng phương pháp tính phí FIFO | Boolean | - | - | - | 1 | pms-scm-frm/xb_stock/wizard/wizard_stock_report_common.py:43 |
| `product_id` | Sản phẩm | Many2one | - | True | - | - | pms-scm-frm/l10n_vn_xb_stock_reports/wizard/l10n_vn_c200_s10dn.py:9 |
| `description` | Mô tả Hàng hoá | Text | - | - | True | 1 | pms-scm-frm/l10n_vn_xb_stock_reports/wizard/l10n_vn_c200_s10dn.py:10 |
| `uom_id` | Đơn vị tính | Many2one | - | - | True | 1 | pms-scm-frm/l10n_vn_xb_stock_reports/wizard/l10n_vn_c200_s10dn.py:11 |
| `report_template` | Mẫu báo cáo | Selection | 'c99' | True | - | - | pms-scm-frm/l10n_vn_xb_stock_reports/wizard/l10n_vn_c200_s10dn.py:12 |

Khóa context theo lớp:
- `xb_stock` pms-scm-frm/xb_stock/wizard/wizard_stock_report_common.py:152 (không gọi super): `company_id`, `date_from`, `date_to`, `warehouse_id`

## 4. Khóa dòng `_get_lines` theo lớp

- `l10n_vn_xb_stock_reports` pms-scm-frm/l10n_vn_xb_stock_reports/report/report_c200_s10dn.py:126 (viết lại, không gọi super): 
- `l10n_vn_xb_stock_reports` pms-scm-frm/l10n_vn_xb_stock_reports/report/report_c99_s10dn.py:59: 

## 5. Cờ rủi ro (script)

`report_action`, `version_mismatch`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_stock_reports/report/report_c200_s10dn.py`
- `pms-scm-frm/l10n_vn_xb_stock_reports/report/report_c99_s10dn.py`
- `pms-scm-frm/l10n_vn_xb_stock_reports/views/stock_report_view.xml`
- `pms-scm-frm/l10n_vn_xb_stock_reports/wizard/l10n_vn_c200_s10dn.py`
- `pms-scm-frm/l10n_vn_xb_stock_reports/wizard/l10n_vn_c200_s10dn_views.xml`
