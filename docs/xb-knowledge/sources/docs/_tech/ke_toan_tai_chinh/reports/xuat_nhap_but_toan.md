# Hồ sơ kỹ thuật: Xuất/Nhập bút toán

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `ecccdcbea0178567e25e1b6a7b669c6d`). Không chép code.

- report_id: `cc1_account_report:action_print_export_journal_entries`; loại: In chứng từ; model/xmlid: `cc1_account_report.action_print_export_journal_entries`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/xuat_nhap_but_toan.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_account_report` | có | có | cc1/cc1_account_report/data/ir_actions_report_data.xml record cc1_account_report.action_print_export_journal_entries |

## 2. Điểm vào


## 6. File nguồn

- `cc1/cc1_account_report/data/ir_actions_report_data.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_account_report:action_print_export_journal_entries

- Model: `account.move`; report_type: `controller`; report_name: `export_journal_entries`; output_file: `xlsx`
- print_report_name: `'export_journal_entries'`
- Lớp action: cc1_account_report (cc1/cc1_account_report/data/ir_actions_report_data.xml)
- File mẫu: `cc1/cc1_account_report/templates/ods/export_journal_entries_template.ods`

## Bảng cột theo vòng lặp

Vòng lặp `invoice in data['_object_']` (sheet Sheet1, hàng thân 7)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Line ID / id | `line.id` |
| 2 | ID | `invoice.id` |
| 3 | Accounting Date | `invoice.invoice_date.strftime('%d/%m/%Y') if invoice.invoice_date else ''` |
| 4 | Number | `invoice.name or ''` |
| 5 | Reference | `invoice.ref or ''` |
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

Vòng lặp `line in invoice.line_ids.search([('id', 'in', invoice.line_ids.ids), ('display_type', 'not in', ['line_section', 'line_note'])], order='line_group, debit desc, credit')` (sheet Sheet1, hàng thân 7)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Line ID / id | `line.id` |
| 2 | ID | `invoice.id` |
| 3 | Accounting Date | `invoice.invoice_date.strftime('%d/%m/%Y') if invoice.invoice_date else ''` |
| 4 | Number | `invoice.name or ''` |
| 5 | Reference | `invoice.ref or ''` |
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
| Sheet1/7/1 | `line.id` |
| Sheet1/7/2 | `invoice.id` |
| Sheet1/7/3 | `invoice.invoice_date.strftime('%d/%m/%Y') if invoice.invoice_date else ''` |
| Sheet1/7/4 | `invoice.name or ''` |
| Sheet1/7/5 | `invoice.ref or ''` |
| Sheet1/7/6 | `line.invoice_date.strftime('%d/%m/%Y') if line.invoice_date else ''` |
| Sheet1/7/7 | `line.account_id.code or ''` |
| Sheet1/7/8 | `line.account_id.name or ''` |
| Sheet1/7/9 | `line.partner_id.ref or ''` |
| Sheet1/7/10 | `line.partner_id.name or ''` |
| Sheet1/7/11 | `line.name or ''` |
| Sheet1/7/12 | `line.serial_no or ''` |
| Sheet1/7/13 | `line.debit or 0` |
| Sheet1/7/14 | `line.credit or 0` |
| Sheet1/7/15 | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('code')))` |
| Sheet1/7/16 | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('name')))` |
| Sheet1/7/17 | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('code')))` |
| Sheet1/7/18 | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('name')))` |
| Sheet1/7/19 | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('code')))` |
| Sheet1/7/20 | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('name')))` |
| Sheet1/7/21 | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('code')))` |
| Sheet1/7/22 | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('name')))` |
| Sheet1/7/23 | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.cost_item_plan']).mapped('code')))` |
| Sheet1/7/24 | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.cost_item_plan']).mapped('name')))` |

## Nhãn tĩnh

export_journal_entries, Line ID, ID, Accounting Date, Number, Reference, Invoice/Bill Date, Account, Account Name, Partner Ref., Partner, Label, Serial Number, Debit, Credit, Business Units, Name Business Units, Business Plans, Name Business Plans, Departments, Name Departments, Revenue Items, Name Revenue Items, Cost Items, Name Cost Items, id, invoice_date, account_code, partner_ref, partner_name, name, serial_no, debit, credit, analytic.business_unit_plan, analytic.project_plan, analytic.department_plan, analytic.revenue_item_plan, analytic.cost_item_plan, start_lines, end_lines

## Điều kiện (if)

## custom_report()
- cc1_frm `pms-scm-frm/cc1_frm/models/account_move.py:64` (account.move) nhánh=không; khớp báo cáo này=False; khóa=['account_credit', 'label']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 0
- Không thấy trường thiếu.
