# Hồ sơ kỹ thuật: Chứng từ hạch toán

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `aaa2aa274811daf49444f818b50ff323`). Không chép code.

- report_id: `cc1_frm:report_chung_tu_hach_toan`; loại: In chứng từ; model/xmlid: `cc1_frm.report_chung_tu_hach_toan`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/chung_tu_hach_toan.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_frm` | có | có | pms-scm-frm/cc1_frm/reports/account_payment_report.xml record cc1_frm.report_chung_tu_hach_toan |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/cc1_frm/reports/account_payment_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_frm:report_chung_tu_hach_toan

- Model: `account.move`; report_type: `controller`; report_name: `cc1_frm.chung_tu_hach_toan`; output_file: `pdf`
- print_report_name: `'[%s] Chứng từ hạch toán' % (object.name or 'N/A')`
- Lớp action: cc1_frm (pms-scm-frm/cc1_frm/reports/account_payment_report.xml)
- File mẫu: `pms-scm-frm/cc1_frm/templates/chung_tu_hach_toan_template.ods`

## Bảng cột theo vòng lặp

Vòng lặp `idx, line in enumerate(data._object_.line_ids.search([('id', 'in', data._object_.line_ids.ids), ('display_type', 'not in', ['line_section', 'line_note'])], order='line_group, debit desc, credit'))` (sheet Sheet1, hàng thân 10)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | TÀI KHOẢN | `line.account_id.code or ''` |
| 2 | TÊN TÀI KHOẢN | `line.account_id.name or ''` |
| 3 | DIỂN GIẢI | `line.name or ''` |
| 6 | MÃ VỤ VIỆC | `' - '.join(filter(None, (line._get_analytic_accounts_by_keys_plan(['analytic.construction_plan']) or line._get_analytic_accounts_by_keys_plan(['analytic.department_plan'])).mapped('code')))` |
| 8 | PS NỢ | `line.debit or 0` |
| 9 | PS CÓ | `line.credit or 0` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/1/1 | `(data._object_.company_id.name or '').upper()` |
| Sheet1/2/1 | `data._object_.company_id.partner_id.contact_address_inline or ''` |
| Sheet1/4/2 | `(data['_object_'][data._object_.company_id.payment_order_report_seq] or '') if data._object_.company_id.payment_order_report_seq else ''` |
| Sheet1/4/5 | `data._object_.invoice_date.strftime('%d/%m/%Y') if data._object_.invoice_date else ''` |
| Sheet1/4/8 | `data._object_.date.strftime('%d/%m/%Y') if data._object_.date else ''` |
| Sheet1/5/2 | `(data._object_.partner_id or data._object_.line_ids.partner_id)[:1].ref or ''` |
| Sheet1/5/5 | `(data._object_.partner_id or data._object_.line_ids.partner_id)[:1].name or ''` |
| Sheet1/6/2 | `data._object_.description or ''` |
| Sheet1/10/1 | `line.account_id.code or ''` |
| Sheet1/10/2 | `line.account_id.name or ''` |
| Sheet1/10/3 | `line.name or ''` |
| Sheet1/10/6 | `' - '.join(filter(None, (line._get_analytic_accounts_by_keys_plan(['analytic.construction_plan']) or line._get_analytic_accounts_by_keys_plan(['analytic.department_plan'])).mapped('code')))` |
| Sheet1/10/8 | `line.debit or 0` |
| Sheet1/10/9 | `line.credit or 0` |
| Sheet1/12/8 | `sum(data['_object_'].line_ids.mapped('debit'))` |
| Sheet1/12/9 | `sum(data['_object_'].line_ids.mapped('credit'))` |
| Sheet1/14/1 | `data._object_.with_context(lang='vi_VN').currency_id.amount_to_text(sum(data['_object_'].line_ids.mapped('debit'))).capitalize() if data._object_.currency_id else ''` |
| Sheet1/16/1 | `data['_object_'].ref or ''` |

## Nhãn tĩnh

CHỨNG TỪ HẠCH TOÁN, Số chứng từ, Ngày chứng từ, Ngày hạch toán, Mã khách hàng, Tên khách hàng, Nội dung, TÀI KHOẢN, TÊN TÀI KHOẢN, DIỂN GIẢI, MÃ VỤ VIỆC, PS NỢ, PS CÓ, TỔNG CỘNG, Ngày ...... tháng ...... năm 20...…, KẾ TOÁN TRƯỞNG, NGƯỜI LẬP, (Ký, họ tên), (Ký, họ tên)

## Điều kiện (if)

## custom_report()
- cc1_frm `pms-scm-frm/cc1_frm/models/account_move.py:64` (account.move) nhánh=không; khớp báo cáo này=False; khóa=['account_credit', 'label']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 2
- Không thấy trường thiếu.
