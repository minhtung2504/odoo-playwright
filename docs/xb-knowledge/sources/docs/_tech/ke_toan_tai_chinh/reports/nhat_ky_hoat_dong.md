# Hồ sơ kỹ thuật: Nhật ký hoạt động

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `410c5524842f0a7ddb5a83be9540f19c`). Không chép code.

- report_id: `xb_sign:action_sign_request_print_logs`; loại: In chứng từ; model/xmlid: `xb_sign.action_sign_request_print_logs`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/nhat_ky_hoat_dong.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_sign` | có | có | xboss/core/xb_sign/report/sign_log_reports.xml record xb_sign.action_sign_request_print_logs |
| `xb_sign_mysign` | có | có | xboss/core/xb_sign_mysign/report/sign_mysign_log_reports.xml template xb_sign_mysign.sign_request_logs_user |

## 2. Điểm vào


## 6. File nguồn

- `xboss/core/xb_sign/report/sign_log_reports.xml`
- `xboss/core/xb_sign_mysign/report/sign_mysign_log_reports.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: xb_sign:action_sign_request_print_logs

- Model: `sign.request`; report_type: `qweb-pdf`; report_name: `xb_sign.sign_request_logs_user`; output_file: `-`
- print_report_name: `-`
- Lớp action: xb_sign (xboss/core/xb_sign/report/sign_log_reports.xml)

## QWeb
- Template: `xb_sign.sign_request_logs_user`; t-call: ['web.external_layout', 'web.html_container']
- Chuỗi kế thừa: xb_sign.sign_request_logs_user (xboss/core/xb_sign/report/sign_log_reports.xml); xb_sign_mysign.sign_request_logs_user (xboss/core/xb_sign_mysign/report/sign_mysign_log_reports.xml)

Bảng trong `xb_sign.sign_request_logs_user`: th = ['Signatory', 'Email', 'Email Verification', 'Phone']
  - tr foreach=o.sudo().request_item_ids: [['t-field=sri.partner_id.name'], ['t-field=sri.partner_id.email'], [''], ["t-value=''.join(['******', sri.sms_number[-4:]])", 't-out=number']]
  - tr foreach=o.sudo().request_item_ids: [['t-field=sri.frame_hash']]

Bảng trong `xb_sign.sign_request_logs_user`: th = ['Action', 'By', 'Date (UTC)', 'Geolocation', 'IP']
  - tr foreach=change_logs: [['t-field=log.action', 't-att-src=image_data_uri(log.sign_request_item_id.signature)'], ['t-field=log.partner_id', 't-field=log.partner_id.email'], ['t-field=log.log_date'], ['t-field=log.latitude', 't-field=log.longitude'], ['t-field=log.ip']]
  - tr foreach=change_logs: [['t-field=log.log_hash']]

Bảng trong `xb_sign.sign_request_logs_user`: th = ['Viewed/downloaded by', 'Date (UTC)', 'State', 'Geolocation', 'ip']
  - tr foreach=view_logs: [['t-field=log.partner_id', 't-field=log.partner_id.email'], ['t-field=log.log_date'], ['t-field=log.request_state'], ['t-field=log.latitude', 't-field=log.longitude'], ['t-field=log.ip']]

Vòng lặp: `o in docs`; `sri in o.sudo().request_item_ids`; `log in change_logs`; `log in view_logs`

Ô in ra:
- `{'tag': 't', 't-value': "datetime.datetime.utcnow().strftime('%Y-%m-%d - %H:%M:%S')"}`
- `{'tag': 't', 't-value': "o.with_context(tz='UTC')"}`
- `{'tag': 't', 't-value': "o.sudo().sign_log_ids.filtered(lambda l: l.action == 'open')"}`
- `{'tag': 't', 't-value': 'o.sudo().sign_log_ids - view_logs'}`
- `{'tag': 't', 't-value': "o.sudo().sign_log_ids.filtered(lambda l: l.action == 'create')"}`
- `{'tag': 'strong', 't-field': 'o.reference'}`
- `{'tag': 'span', 't-out': 'print_date'}`
- `{'tag': 'span', 't-field': 'o.create_uid.sudo().partner_id.name'}`
- `{'tag': 'span', 't-field': 'o.create_date'}`
- `{'tag': 'span', 't-out': 'creation_log and creation_log[0].ip'}`
- `{'tag': 'span', 't-out': 'len(o.sudo().request_item_ids)'}`
- `{'tag': 'span', 't-out': 'o.id'}`
- `{'tag': 'small', 't-out': 'creation_log and creation_log[0].log_hash'}`
- `{'tag': 't', 't-value': 'o.sudo().request_item_ids.filtered(lambda i: i.sms_token)'}`
- `{'tag': 'span', 't-field': 'sri.partner_id.name'}`
- `{'tag': 'span', 't-field': 'sri.partner_id.email'}`
- `{'tag': 't', 't-value': "''.join(['******', sri.sms_number[-4:]])"}`
- `{'tag': 'span', 't-out': 'number'}`
- `{'tag': 'pre', 't-field': 'sri.frame_hash'}`
- `{'tag': 't', 't-value': 'o.sudo().request_item_ids.filtered(lambda i: i.sms_token)'}`
- `{'tag': 'span', 't-field': 'log.action'}`
- `{'tag': 'img', 't-att-src': 'image_data_uri(log.sign_request_item_id.signature)', 'if': "log.action == 'sign' and log.sign_request_item_id.signature"}`
- `{'tag': 'span', 't-field': 'log.partner_id'}`
- `{'tag': 'span', 't-field': 'log.partner_id.email', 'if': 'log.partner_id.email'}`
- `{'tag': 'span', 't-field': 'log.log_date'}`
- `{'tag': 'span', 't-field': 'log.latitude'}`
- `{'tag': 'span', 't-field': 'log.longitude'}`
- `{'tag': 'span', 't-field': 'log.ip'}`
- `{'tag': 'pre', 't-field': 'log.log_hash'}`
- `{'tag': 'span', 't-field': 'o.completion_date'}`
- `{'tag': 't', 't-out': "', '.join(o.sudo()._get_final_recipients())"}`
- `{'tag': 'span', 't-field': 'log.partner_id'}`
- `{'tag': 'span', 't-field': 'log.partner_id.email'}`
- `{'tag': 'span', 't-field': 'log.log_date'}`
- `{'tag': 'span', 't-field': 'log.request_state'}`
- `{'tag': 'span', 't-field': 'log.latitude'}`
- `{'tag': 'span', 't-field': 'log.longitude'}`
- `{'tag': 'span', 't-field': 'log.ip'}`
- `{'tag': 't', 't-value': 'o.sudo().request_item_ids.filtered(lambda i: i.mysign_base64_hash)'}`

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 9
- Không thấy trường thiếu.
