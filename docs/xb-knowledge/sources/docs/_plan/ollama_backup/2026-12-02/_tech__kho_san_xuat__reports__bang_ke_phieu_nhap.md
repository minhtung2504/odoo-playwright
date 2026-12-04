# Hồ sơ kỹ thuật: Bảng kê phiếu nhập

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `dc96a0c8877a75bc6230cca5eadd91bd`). Không chép code.

- report_id: `cc1_stock_report:stock.receipt.register.wizard`; loại: Wizard (PDF/Excel); model/xmlid: `stock.receipt.register.wizard`
- Tài liệu người dùng: `kho_san_xuat/reports/bang_ke_phieu_nhap.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_stock_report` | có | có | pms-scm-frm/cc1_stock_report/reports/stock_receipt_report.xml record cc1_stock_report.action_stock_delivery_pdf<br>pms-scm-frm/cc1_stock_report/reports/stock_receipt_report.xml record cc1_stock_report.action_stock_receipt_pdf<br>pms-scm-frm/cc1_stock_report/wizards/stock_receipt_register.py:13 StockReceiptRegisterWizard<br>pms-scm-frm/cc1_stock_report/wizards/stock_receipt_register_views.xml record cc1_stock_report.action_stock_delivery_register<br>pms-scm-frm/cc1_stock_report/wizards/stock_receipt_register_views.xml record cc1_stock_report.action_stock_receipt_register<br>pms-scm-frm/cc1_stock_report/wizards/stock_receipt_register_views.xml record cc1_stock_report.stock_delivery_register_form<br>pms-scm-frm/cc1_stock_report/wizards/stock_receipt_register_views.xml record cc1_stock_report.stock_receipt_register_form<br>pms-scm-frm/cc1_stock_report/wizards/stock_receipt_register_views.xml view cc1_stock_report.stock_delivery_register_form |

## 2. Điểm vào

- Menu `cc1_stock_report.menu_stock_receipt_register`: Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê phiếu nhập (nhóm `account.group_account_user`)
- Menu `cc1_stock_report.menu_stock_delivery_register`: Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê phiếu xuất (nhóm `account.group_account_user`)
- actions: `cc1_stock_report.action_stock_receipt_register`, `cc1_stock_report.action_stock_delivery_register`
- parsers: `report.cc1_stock_report.stock_receipt_pdf`, `report.cc1_stock_report.stock_delivery_pdf`
- In: `cc1_stock_report.action_stock_receipt_pdf` (controller, template `cc1_stock_report.stock_receipt_pdf`)
- In: `cc1_stock_report.action_stock_delivery_pdf` (controller, template `cc1_stock_report.stock_delivery_pdf`)

## 3. Bộ lọc

| Field | Nhãn VI | Kiểu | Mặc định (code) | Bắt buộc | Chỉ đọc | Ẩn khi | Khai báo |
|---|---|---|---|---|---|---|---|
| `operation_type` | Loại hoạt động | Selection | 'incoming' | True | True | 1 | pms-scm-frm/cc1_stock_report/wizards/stock_receipt_register.py:18 |
| `date_from` | Từ ngày | Date | lambda self: fields.Date.context_today(self).replace(day=1) | True | - | - | pms-scm-frm/cc1_stock_report/wizards/stock_receipt_register.py:22 |
| `date_to` | Đến ngày | Date | fields.Date.context_today | True | - | - | pms-scm-frm/cc1_stock_report/wizards/stock_receipt_register.py:26 |
| `company_id` | Công ty | Many2one | lambda self: self.env.company | True | - | 1 | pms-scm-frm/cc1_stock_report/wizards/stock_receipt_register.py:27 |
| `warehouse_id` | Kho | Many2one | - | - | - | - | pms-scm-frm/cc1_stock_report/wizards/stock_receipt_register.py:30 |

Khóa context theo lớp:

## 5. Cờ rủi ro (script)

`act_url`, `report_action`, `xlsxwriter`

## 6. File nguồn

- `pms-scm-frm/cc1_stock_report/reports/stock_receipt_report.xml`
- `pms-scm-frm/cc1_stock_report/wizards/stock_receipt_register.py`
- `pms-scm-frm/cc1_stock_report/wizards/stock_receipt_register_views.xml`
