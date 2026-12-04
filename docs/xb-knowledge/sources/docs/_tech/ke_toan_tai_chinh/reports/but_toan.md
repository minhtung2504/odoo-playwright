# Hồ sơ kỹ thuật: Bút toán

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `2b0c0e9b6d66083168b24cddaae2ffa5`). Không chép code.

- report_id: `xb_account_reports:action_print_journal_entries`; loại: In chứng từ; model/xmlid: `xb_account_reports.action_print_journal_entries`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/but_toan.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account_reports` | có | có | pms-scm-frm/xb_account_reports/data/ir_actions_report_data.xml record xb_account_reports.action_print_journal_entries |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/xb_account_reports/data/ir_actions_report_data.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: xb_account_reports:action_print_journal_entries

- Model: `account.move`; report_type: `controller`; report_name: `journal_entries_report`; output_file: `xlsx`
- print_report_name: `'JournalEntries_%s' % (object.create_date.today().strftime('%m%d%Y'))`
- Lớp action: xb_account_reports (pms-scm-frm/xb_account_reports/data/ir_actions_report_data.xml)
- File mẫu: `pms-scm-frm/xb_account_reports/templates/ods/journal_entries_template.ods`

## Bảng cột theo vòng lặp

Vòng lặp `doc in data['_object_']` (sheet Sheet1, hàng thân 4)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Tên hiển thị | `doc.display_name or ''` |
| 2 | IPC | `doc.custom_construction_ipc_id.display_name or ''` |
| 3 | Tham chiếu | `doc.ref or ''` |
| 4 | Ngày hoạch toán | `doc.post_date.strftime('%d/%m/%Y') if doc.post_date else ''` |
| 5 | Analytic Distribution | `doc.display_analytic_distribution_for_report()` |
| 6 | Sổ nhật ký | `doc.journal_id.name or ''` |
| 7 | Tự động vào sổ | `doc.auto_post and dict(doc._fields['auto_post']._description_selection(doc.env)).get(doc.auto_post) or ''` |
| 8 | Cần kiểm tra | `'Yes' if doc.to_check else 'No'` |
| 9 | Vị trí tài chính | `doc.fiscal_position_id.display_name or ''` |
| 10 | Is Initial Balance | `'Yes' if doc.is_initial_balance else 'No'` |
| 11 | Đối tác | `line.partner_id.name or ''` |
| 12 | Sản phẩm | `line.product_id.name or ''` |
| 13 | Tài khoản | `line.account_id.display_name or ''` |
| 14 | Tài khoản đối chiếu | `'Yes' if line.is_account_reconcile else 'No'` |
| 15 | Nhãn | `line.name or ''` |
| 16 | Phân bổ phân tích | `line.display_analytic_distribution_for_report()` |
| 17 | Nợ | `line.debit or 0` |
| 18 | Có | `line.credit or 0` |
| 19 | Tiền tệ | `line.currency_id.name or ''` |
| 20 | Thuế | `' | '.join(line.tax_ids.mapped('name'))` |
| 21 | Ngày chiết khấu | `line.discount_date.strftime('%d/%m/%Y') if line.discount_date else ''` |
| 22 | Số tiền chiết khấu theo loại tiền tệ | `line.discount_amount_currency or 0` |

Vòng lặp `line in doc.line_ids` (sheet Sheet1, hàng thân 4)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Tên hiển thị | `doc.display_name or ''` |
| 2 | IPC | `doc.custom_construction_ipc_id.display_name or ''` |
| 3 | Tham chiếu | `doc.ref or ''` |
| 4 | Ngày hoạch toán | `doc.post_date.strftime('%d/%m/%Y') if doc.post_date else ''` |
| 5 | Analytic Distribution | `doc.display_analytic_distribution_for_report()` |
| 6 | Sổ nhật ký | `doc.journal_id.name or ''` |
| 7 | Tự động vào sổ | `doc.auto_post and dict(doc._fields['auto_post']._description_selection(doc.env)).get(doc.auto_post) or ''` |
| 8 | Cần kiểm tra | `'Yes' if doc.to_check else 'No'` |
| 9 | Vị trí tài chính | `doc.fiscal_position_id.display_name or ''` |
| 10 | Is Initial Balance | `'Yes' if doc.is_initial_balance else 'No'` |
| 11 | Đối tác | `line.partner_id.name or ''` |
| 12 | Sản phẩm | `line.product_id.name or ''` |
| 13 | Tài khoản | `line.account_id.display_name or ''` |
| 14 | Tài khoản đối chiếu | `'Yes' if line.is_account_reconcile else 'No'` |
| 15 | Nhãn | `line.name or ''` |
| 16 | Phân bổ phân tích | `line.display_analytic_distribution_for_report()` |
| 17 | Nợ | `line.debit or 0` |
| 18 | Có | `line.credit or 0` |
| 19 | Tiền tệ | `line.currency_id.name or ''` |
| 20 | Thuế | `' | '.join(line.tax_ids.mapped('name'))` |
| 21 | Ngày chiết khấu | `line.discount_date.strftime('%d/%m/%Y') if line.discount_date else ''` |
| 22 | Số tiền chiết khấu theo loại tiền tệ | `line.discount_amount_currency or 0` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/4/1 | `doc.display_name or ''` |
| Sheet1/4/2 | `doc.custom_construction_ipc_id.display_name or ''` |
| Sheet1/4/3 | `doc.ref or ''` |
| Sheet1/4/4 | `doc.post_date.strftime('%d/%m/%Y') if doc.post_date else ''` |
| Sheet1/4/5 | `doc.display_analytic_distribution_for_report()` |
| Sheet1/4/6 | `doc.journal_id.name or ''` |
| Sheet1/4/7 | `doc.auto_post and dict(doc._fields['auto_post']._description_selection(doc.env)).get(doc.auto_post) or ''` |
| Sheet1/4/8 | `'Yes' if doc.to_check else 'No'` |
| Sheet1/4/9 | `doc.fiscal_position_id.display_name or ''` |
| Sheet1/4/10 | `'Yes' if doc.is_initial_balance else 'No'` |
| Sheet1/4/11 | `line.partner_id.name or ''` |
| Sheet1/4/12 | `line.product_id.name or ''` |
| Sheet1/4/13 | `line.account_id.display_name or ''` |
| Sheet1/4/14 | `'Yes' if line.is_account_reconcile else 'No'` |
| Sheet1/4/15 | `line.name or ''` |
| Sheet1/4/16 | `line.display_analytic_distribution_for_report()` |
| Sheet1/4/17 | `line.debit or 0` |
| Sheet1/4/18 | `line.credit or 0` |
| Sheet1/4/19 | `line.currency_id.name or ''` |
| Sheet1/4/20 | `' | '.join(line.tax_ids.mapped('name'))` |
| Sheet1/4/21 | `line.discount_date.strftime('%d/%m/%Y') if line.discount_date else ''` |
| Sheet1/4/22 | `line.discount_amount_currency or 0` |

## Nhãn tĩnh

Tên hiển thị, IPC, Tham chiếu, Ngày hoạch toán, Analytic Distribution, Sổ nhật ký, Tự động vào sổ, Cần kiểm tra, Vị trí tài chính, Is Initial Balance, Đối tác, Sản phẩm, Tài khoản, Tài khoản đối chiếu, Nhãn, Phân bổ phân tích, Nợ, Có, Tiền tệ, Thuế, Ngày chiết khấu, Số tiền chiết khấu theo loại tiền tệ

## Điều kiện (if)

## custom_report()
- cc1_frm `pms-scm-frm/cc1_frm/models/account_move.py:64` (account.move) nhánh=không; khớp báo cáo này=False; khóa=['account_credit', 'label']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {'line in doc.line_ids': 'account.move.line'}
- Số chuỗi đã dò: 26
- Không thấy trường thiếu.
