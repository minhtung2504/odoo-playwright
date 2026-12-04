# Hồ sơ kỹ thuật: Phiếu Chi

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `aaa2aa274811daf49444f818b50ff323`). Không chép code.

- report_id: `cc1_frm:report_phieu_chi_pdf`; loại: In chứng từ; model/xmlid: `cc1_frm.report_phieu_chi_pdf`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/phieu_chi.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_frm` | có | có | pms-scm-frm/cc1_frm/reports/account_payment_report.xml record cc1_frm.report_phieu_chi_pdf |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/cc1_frm/reports/account_payment_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_frm:report_phieu_chi_pdf

- Model: `account.payment`; report_type: `controller`; report_name: `cc1_frm.phieu_chi_payment`; output_file: `pdf`
- print_report_name: `'[%s] Phiếu Chi' % (object.name or 'N/A')`
- Lớp action: cc1_frm (pms-scm-frm/cc1_frm/reports/account_payment_report.xml)
- File mẫu: `pms-scm-frm/cc1_frm/templates/phieu_chi_template.ods`

## Bảng cột theo vòng lặp

Vòng lặp `account, lines in data['_object_'].line_ids.filtered(lambda l: l.debit > 0).grouped('account_id').items()` (sheet Sheet1, hàng thân 6)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 10 | ? | `account.code or ''` |
| 11 | ? | `sum(lines.mapped('debit'))` |

Vòng lặp `account, lines in data['_object_'].line_ids.filtered(lambda l: l.credit > 0).grouped('account_id').items()` (sheet Sheet1, hàng thân 9)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 10 | ? | `account.code or ''` |
| 11 | ? | `sum(lines.mapped('credit'))` |

Vòng lặp `account, lines in data['_object_'].line_ids.filtered(lambda l: l.debit > 0).grouped('account_id').items()` (sheet Sheet1, hàng thân 32)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 10 | ? | `account.code or ''` |
| 11 | ? | `sum(lines.mapped('debit'))` |

Vòng lặp `account, lines in data['_object_'].line_ids.filtered(lambda l: l.credit > 0).grouped('account_id').items()` (sheet Sheet1, hàng thân 35)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 10 | ? | `account.code or ''` |
| 11 | ? | `sum(lines.mapped('credit'))` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/1/1 | `(data['_object_'].company_id.name or '').upper()` |
| Sheet1/2/1 | `data['_object_'].company_id._get_str_company_address_for_report()` |
| Sheet1/3/1 | `data['_object_'].date.strftime("Ngày %d tháng %m năm %Y") if data['_object_'].date else "Ngày .... tháng .... năm 20...."` |
| Sheet1/4/10 | `(data['_object_'][data._object_.company_id.payment_order_report_seq] or '') if data._object_.company_id.payment_order_report_seq else ''` |
| Sheet1/6/10 | `account.code or ''` |
| Sheet1/6/11 | `sum(lines.mapped('debit'))` |
| Sheet1/9/10 | `account.code or ''` |
| Sheet1/9/11 | `sum(lines.mapped('credit'))` |
| Sheet1/12/3 | `(data['_object_'].beneficiary_id or data['_object_'].partner_id).commercial_partner_id.name or ''` |
| Sheet1/13/3 | `(data['_object_'].beneficiary_id or data['_object_'].partner_id).commercial_company_name or ''` |
| Sheet1/14/3 | `(data['_object_'].beneficiary_id or data['_object_'].partner_id).contact_address_inline or ''` |
| Sheet1/15/3 | `data['_object_'].payment_reference or ''` |
| Sheet1/16/3 | `data['_tools_'].format_amount((data['_object_'].amount or 0), (data['_object_'].currency_id or data['_object_'].company_currency_id))` |
| Sheet1/17/3 | `(data['_object_'].currency_id or data['_object_'].company_currency_id).with_context(lang='vi_VN').amount_to_text((data['_object_'].amount or 0)).capitalize()` |
| Sheet1/18/3 | `"%s chứng từ gốc." % (data['_object_'].payment_id.no_of_origin or '…')` |
| Sheet1/22/5 | `(data['_object_'].create_uid.name or '')` |
| Sheet1/26/1 | `data['_object_'].create_uid.name or '' ; data['_tools_'].format_datetime(data['_object_'].create_date, tz='Asia/Ho_Chi_Minh', dt_format='dd/MM/yyyy HH:mm:ss')` |
| Sheet1/27/1 | `(data['_object_'].company_id.name or '').upper()` |
| Sheet1/28/1 | `data['_object_'].company_id._get_str_company_address_for_report()` |
| Sheet1/29/1 | `data['_object_'].date.strftime("Ngày %d tháng %m năm %Y") if data['_object_'].date else "Ngày .... tháng .... năm 20...."` |
| Sheet1/30/10 | `(data['_object_'][data._object_.company_id.payment_order_report_seq] or '') if data._object_.company_id.payment_order_report_seq else ''` |
| Sheet1/32/10 | `account.code or ''` |
| Sheet1/32/11 | `sum(lines.mapped('debit'))` |
| Sheet1/35/10 | `account.code or ''` |
| Sheet1/35/11 | `sum(lines.mapped('credit'))` |
| Sheet1/38/3 | `(data['_object_'].beneficiary_id or data['_object_'].partner_id).commercial_partner_id.name or ''` |
| Sheet1/39/3 | `(data['_object_'].beneficiary_id or data['_object_'].partner_id).commercial_company_name or ''` |
| Sheet1/40/3 | `(data['_object_'].beneficiary_id or data['_object_'].partner_id).contact_address_inline or ''` |
| Sheet1/41/3 | `data['_object_'].payment_reference or ''` |
| Sheet1/42/3 | `data['_tools_'].format_amount((data['_object_'].amount or 0), (data['_object_'].currency_id or data['_object_'].company_currency_id))` |
| Sheet1/43/3 | `(data['_object_'].currency_id or data['_object_'].company_currency_id).with_context(lang='vi_VN').amount_to_text((data['_object_'].amount or 0)).capitalize()` |
| Sheet1/44/3 | `"%s chứng từ gốc." % (data['_object_'].payment_id.no_of_origin or '…')` |
| Sheet1/48/5 | `(data['_object_'].create_uid.name or '')` |
| Sheet1/52/1 | `data['_object_'].create_uid.name or '' ; data['_tools_'].format_datetime(data['_object_'].create_date, tz='Asia/Ho_Chi_Minh', dt_format='dd/MM/yyyy HH:mm:ss')` |

## Nhãn tĩnh

Mẫu số 02 – TT, Theo TT200/2014/TT-BTC, Số:, Nợ:, Có:, Người nhận, :, Đơn vị, :, Địa chỉ, :, Lý do chi, :, Số tiền, :, Bằng chữ, :, Kèm theo, :, Ngày ...... tháng ...... năm 20...…, Tổng giám đốc, Kế toán trưởng, Người lập phiếu, Thủ quỹ, Người nộp tiền, Đã nhận đủ số tiền (viết bằng chữ):, Mẫu số 02 – TT, Theo TT200/2014/TT-BTC, Số:, Nợ:, Có:, Người nhận, :, Đơn vị, :, Địa chỉ, :, Lý do chi, :, Số tiền, :, Bằng chữ, :, Kèm theo, :, Ngày ...... tháng ...... năm 20...…, Tổng giám đốc, Kế toán trưởng, Người lập phiếu, Thủ quỹ, Người nộp tiền, Đã nhận đủ số tiền (viết bằng chữ):

## Điều kiện (if)

## custom_report()
- xb_account_reports `pms-scm-frm/xb_account_reports/models/account_payment.py:130` (account.payment) nhánh=không; khớp báo cáo này=False; khóa=[]
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 13
- Không thấy trường thiếu.
