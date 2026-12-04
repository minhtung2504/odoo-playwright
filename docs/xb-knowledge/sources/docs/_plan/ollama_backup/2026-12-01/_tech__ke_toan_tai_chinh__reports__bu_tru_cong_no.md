# Hồ sơ kỹ thuật: Bù trừ công nợ

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `1161a064116706e109c016817190bf59`). Không chép code.

- report_id: `xb_account_business_offset:action_report_account_business_offset`; loại: In chứng từ; model/xmlid: `xb_account_business_offset.action_report_account_business_offset`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/bu_tru_cong_no.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account_business_offset` | có | có | pms-scm-frm/xb_account_business_offset/report/account_business_offset_report.xml record xb_account_business_offset.action_report_account_business_offset |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/xb_account_business_offset/report/account_business_offset_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: xb_account_business_offset:action_report_account_business_offset

- Model: `account.business.offset`; report_type: `qweb-pdf`; report_name: `xb_account_business_offset.report_account_business_offset`; output_file: `-`
- print_report_name: `'CTCN - %s' % (object.name)`
- Lớp action: xb_account_business_offset (pms-scm-frm/xb_account_business_offset/report/account_business_offset_report.xml)

## QWeb
- Template: `xb_account_business_offset.report_account_business_offset`; t-call: ['web.external_layout', 'web.html_container']
- Chuỗi kế thừa: xb_account_business_offset.report_account_business_offset (pms-scm-frm/xb_account_business_offset/report/account_business_offset_templates.xml)

Bảng trong `xb_account_business_offset.report_account_business_offset`: th = []
  - tr foreach=None: [['Type:'], ['t-field=o.offset_type_id']]
  - tr foreach=None: [['Partner:'], ['t-field=o.partner_id'], ['Date:'], ['t-field=o.accounting_date']]
  - tr foreach=None: [['Clearing Partner:'], ['t-field=o.credit_partner_id'], ['Journal:'], ['t-field=o.journal_id']]
  - tr foreach=None: [['Debit Account:'], ['t-field=o.debit_account_id'], ['Credit Account:'], ['t-field=o.credit_account_id']]
  - tr foreach=None: [['Clearing Amount:'], ['t-field=o.amount']]

Bảng trong `xb_account_business_offset.report_account_business_offset`: th = ['Account', 'Partner', 'Debit', 'Credit']
  - tr foreach=None: [['t-field=o.debit_account_id.code', 't-field=o.debit_account_id.name'], ['t-field=o.partner_id'], ['t-field=o.amount'], ['0']]
  - tr foreach=None: [['t-field=o.credit_account_id.code', 't-field=o.credit_account_id.name'], ['t-field=o.credit_partner_id'], ['0'], ['t-field=o.amount']]

Vòng lặp: `o in docs`

Ô in ra:
- `{'tag': 'span', 't-field': 'o.name'}`
- `{'tag': 'span', 't-field': 'o.offset_type_id'}`
- `{'tag': 'span', 't-field': 'o.partner_id'}`
- `{'tag': 'span', 't-field': 'o.accounting_date'}`
- `{'tag': 'span', 't-field': 'o.credit_partner_id'}`
- `{'tag': 'span', 't-field': 'o.journal_id'}`
- `{'tag': 'span', 't-field': 'o.debit_account_id'}`
- `{'tag': 'span', 't-field': 'o.credit_account_id'}`
- `{'tag': 'span', 't-field': 'o.amount'}`
- `{'tag': 'span', 't-field': 'o.description'}`
- `{'tag': 'span', 't-field': 'o.debit_account_id.code'}`
- `{'tag': 'span', 't-field': 'o.debit_account_id.name'}`
- `{'tag': 'span', 't-field': 'o.partner_id'}`
- `{'tag': 'span', 't-field': 'o.amount'}`
- `{'tag': 'span', 't-field': 'o.credit_account_id.code'}`
- `{'tag': 'span', 't-field': 'o.credit_account_id.name'}`
- `{'tag': 'span', 't-field': 'o.credit_partner_id'}`
- `{'tag': 'span', 't-field': 'o.amount'}`

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 14
- Không thấy trường thiếu.
