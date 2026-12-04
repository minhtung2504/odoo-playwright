# Hồ sơ kỹ thuật: Xuất/Nhập hạng mục bút toán

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `ecccdcbea0178567e25e1b6a7b669c6d`). Không chép code.

- report_id: `cc1_account_report:action_print_export_journal_items`; loại: In chứng từ; model/xmlid: `cc1_account_report.action_print_export_journal_items`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/xuat_nhap_hang_muc_but_toan.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_account_report` | có | có | cc1/cc1_account_report/data/ir_actions_report_data.xml record cc1_account_report.action_print_export_journal_items |

## 2. Điểm vào


## 6. File nguồn

- `cc1/cc1_account_report/data/ir_actions_report_data.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_account_report:action_print_export_journal_items

- Model: `account.move.line`; report_type: `controller`; report_name: `export_journal_items`; output_file: `xlsx`
- print_report_name: `'export_journal_items'`
- Lớp action: cc1_account_report (cc1/cc1_account_report/data/ir_actions_report_data.xml)
- File mẫu: `cc1/cc1_account_report/templates/ods/export_journal_items_template.ods`

## Bảng cột theo vòng lặp

Vòng lặp `line in data['_object_']` (sheet Sheet1, hàng thân 6)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Line ID / id | `line.id` |
| 2 | ID | `line.move_id.id` |
| 3 | Accounting Date | `line.move_id.invoice_date.strftime('%d/%m/%Y') if line.move_id.invoice_date else ''` |
| 4 | Number | `line.move_id.name or ''` |
| 5 | Reference | `line.move_id.ref or ''` |
| 6 | Invoice/Bill Date / invoice_date | `line.invoice_date.strftime('%d/%m/%Y') if line.invoice_date else ''` |
| 7 | Account / account_code | `line.account_id.code or ''` |
| 8 | Account Name | `line.account_id.name or ''` |
| 9 | Partner Ref. / partner_ref | `line.partner_id.ref or ''` |
| 10 | Partner / partner_name | `line.partner_id.name or ''` |
| 11 | Label / name | `line.name or ''` |
| 12 | Serial Number / serial_no | `line.serial_no or ''` |
| 13 | Debit / debit | `line.debit or 0` |
| 14 | Credit / credit | `line.credit or 0` |
| 15 | Business Units / analytic.business_unit_plan | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('code')))` |
| 16 | Name Business Units | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('name')))` |
| 17 | Business Plans / analytic.project_plan | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('code')))` |
| 18 | Name Business Plans | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('name')))` |
| 19 | Departments / analytic.department_plan | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('code')))` |
| 20 | Name Departments | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('name')))` |
| 21 | Revenue Items / analytic.revenue_item_plan | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('code')))` |
| 22 | Name Revenue Items | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('name')))` |
| 23 | Cost Items / analytic.cost_item_plan | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.cost_item_plan']).mapped('code')))` |
| 24 | Name Cost Items | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.cost_item_plan']).mapped('name')))` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/6/1 | `line.id` |
| Sheet1/6/2 | `line.move_id.id` |
| Sheet1/6/3 | `line.move_id.invoice_date.strftime('%d/%m/%Y') if line.move_id.invoice_date else ''` |
| Sheet1/6/4 | `line.move_id.name or ''` |
| Sheet1/6/5 | `line.move_id.ref or ''` |
| Sheet1/6/6 | `line.invoice_date.strftime('%d/%m/%Y') if line.invoice_date else ''` |
| Sheet1/6/7 | `line.account_id.code or ''` |
| Sheet1/6/8 | `line.account_id.name or ''` |
| Sheet1/6/9 | `line.partner_id.ref or ''` |
| Sheet1/6/10 | `line.partner_id.name or ''` |
| Sheet1/6/11 | `line.name or ''` |
| Sheet1/6/12 | `line.serial_no or ''` |
| Sheet1/6/13 | `line.debit or 0` |
| Sheet1/6/14 | `line.credit or 0` |
| Sheet1/6/15 | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('code')))` |
| Sheet1/6/16 | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('name')))` |
| Sheet1/6/17 | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('code')))` |
| Sheet1/6/18 | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('name')))` |
| Sheet1/6/19 | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('code')))` |
| Sheet1/6/20 | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('name')))` |
| Sheet1/6/21 | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('code')))` |
| Sheet1/6/22 | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('name')))` |
| Sheet1/6/23 | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.cost_item_plan']).mapped('code')))` |
| Sheet1/6/24 | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.cost_item_plan']).mapped('name')))` |

## Nhãn tĩnh

export_journal_items, Line ID, ID, Accounting Date, Number, Reference, Invoice/Bill Date, Account, Account Name, Partner Ref., Partner, Label, Serial Number, Debit, Credit, Business Units, Name Business Units, Business Plans, Name Business Plans, Departments, Name Departments, Revenue Items, Name Revenue Items, Cost Items, Name Cost Items, id, invoice_date, account_code, partner_ref, partner_name, name, serial_no, debit, credit, analytic.business_unit_plan, analytic.project_plan, analytic.department_plan, analytic.revenue_item_plan, analytic.cost_item_plan, start_lines, end_lines

## Điều kiện (if)

## custom_report()
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 0
- Không thấy trường thiếu.
