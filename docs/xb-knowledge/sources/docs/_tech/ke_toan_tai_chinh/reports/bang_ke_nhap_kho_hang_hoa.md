# Hồ sơ kỹ thuật: Bảng kê nhập kho hàng hóa

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `d69d6e598d0d709d50f21c73f5387a12`). Không chép code.

- report_id: `l10n_vn_xb_stock_reports:wizard.l10n_vn.stock_inout`; loại: Wizard (PDF/Excel); model/xmlid: `wizard.l10n_vn.stock_inout`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/bang_ke_nhap_kho_hang_hoa.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_stock_reports` | có | có | pms-scm-frm/l10n_vn_xb_stock_reports/report/report_stock_inout.py:7 ReportStockInOut<br>pms-scm-frm/l10n_vn_xb_stock_reports/views/stock_report_view.xml record l10n_vn_xb_stock_reports.act_report_stock_inout<br>pms-scm-frm/l10n_vn_xb_stock_reports/wizard/l10n_vn_stock_inout.py:4 WizardL10nVnStockInout<br>pms-scm-frm/l10n_vn_xb_stock_reports/wizard/l10n_vn_stock_inout_views.xml record l10n_vn_xb_stock_reports.action_wizard_stock_in<br>pms-scm-frm/l10n_vn_xb_stock_reports/wizard/l10n_vn_stock_inout_views.xml record l10n_vn_xb_stock_reports.action_wizard_stock_out<br>pms-scm-frm/l10n_vn_xb_stock_reports/wizard/l10n_vn_stock_inout_views.xml record l10n_vn_xb_stock_reports.wizard_l10n_vn_stock_inout_form |

## 2. Điểm vào

- Menu `l10n_vn_xb_stock_reports.menu_wizard_stock_in`: Tồn kho → Báo cáo luật định Việt Nam → Bảng kê nhập kho hàng hóa (nhóm `stock.group_stock_manager`)
- Menu `l10n_vn_xb_stock_reports.menu_wizard_stock_in_account`: Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê nhập kho hàng hóa (nhóm `account.group_account_user`)
- Menu `l10n_vn_xb_stock_reports.menu_wizard_stock_out`: Tồn kho → Báo cáo luật định Việt Nam → Bảng kê xuất kho hàng hóa (nhóm `stock.group_stock_manager`)
- Menu `l10n_vn_xb_stock_reports.menu_wizard_stock_out_account`: Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê xuất kho hàng hóa (nhóm `account.group_account_user`)
- actions: `l10n_vn_xb_stock_reports.action_wizard_stock_in`, `l10n_vn_xb_stock_reports.action_wizard_stock_out`
- parsers: `report.l10n_vn_xb_stock_reports.report_stockinout`
- In: `l10n_vn_xb_stock_reports.act_report_stock_inout` (qweb-pdf, template `l10n_vn_xb_stock_reports.report_stockinout`)

## 3. Bộ lọc

| Field | Nhãn VI | Kiểu | Mặc định (code) | Bắt buộc | Chỉ đọc | Ẩn khi | Khai báo |
|---|---|---|---|---|---|---|---|
| `date_from` | Từ ngày | Datetime | _default_date_from | True | - | - | pms-scm-frm/xb_stock/wizard/wizard_stock_report_common.py:33 |
| `date_to` | Đến ngày | Datetime | _default_date_to | True | - | - | pms-scm-frm/xb_stock/wizard/wizard_stock_report_common.py:34 |
| `warehouse_id` | Kho hàng | Many2one | - | - | False | 1 | pms-scm-frm/xb_stock/wizard/wizard_stock_report_common.py:35 |
| `location_id` | Địa điểm Kho | Many2one | - | warehouse_id | False | not warehouse_id | pms-scm-frm/xb_stock/wizard/wizard_stock_report_common.py:38 |
| `company_id` | Công ty | Many2one | lambda self: self.env.company | True | - | 1 | pms-scm-frm/xb_stock/wizard/wizard_stock_report_common.py:42 |
| `report_has_fifo_costing_method` | Báo cáo có nhóm sản phẩm áp dụng phương pháp tính phí FIFO | Boolean | - | - | - | 1 | pms-scm-frm/xb_stock/wizard/wizard_stock_report_common.py:43 |
| `type` | Kiểu | Selection | 'in' | True | - | 1 | pms-scm-frm/l10n_vn_xb_stock_reports/wizard/l10n_vn_stock_inout.py:9 |

Khóa context theo lớp:
- `xb_stock` pms-scm-frm/xb_stock/wizard/wizard_stock_report_common.py:152 (không gọi super): `company_id`, `date_from`, `date_to`, `warehouse_id`

## 4. Khóa dòng `_get_lines` theo lớp

- `l10n_vn_xb_stock_reports` pms-scm-frm/l10n_vn_xb_stock_reports/report/report_stock_inout.py:24 (viết lại, không gọi super): 

## 5. Cờ rủi ro (script)

`report_action`, `version_mismatch`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_stock_reports/report/report_stock_inout.py`
- `pms-scm-frm/l10n_vn_xb_stock_reports/views/stock_report_view.xml`
- `pms-scm-frm/l10n_vn_xb_stock_reports/wizard/l10n_vn_stock_inout.py`
- `pms-scm-frm/l10n_vn_xb_stock_reports/wizard/l10n_vn_stock_inout_views.xml`
