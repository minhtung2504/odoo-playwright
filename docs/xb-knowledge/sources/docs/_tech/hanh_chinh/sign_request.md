# Hồ sơ kỹ thuật: `sign.request`

Mô tả: Signature Request  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Signature Request, _rec_name=reference

## Số liệu

- Trường: 44 (Xboss 44, chuẩn bị sửa 0)
- Hàm: 60 (ghi đè hàm chuẩn 0, ghi đè không gọi super 2)
- Nút: 11 (Xboss 11); báo cáo 1; cron 1; record rule 5
- Phát hiện: {'Cao': 4, 'Trung bình': 18, 'Thấp': 24, 'Thông tin': 1}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_sign | Tùy chỉnh Xboss | define | models/sign_request.py:57 |
| xb_sign_extend | Tùy chỉnh Xboss | extend | models/sign_request.py:21 |
| hotfix_xb_sign_extend | Tùy chỉnh Xboss | extend | models/sign_request.py:3 |
| xb_sign_mysign | Tùy chỉnh Xboss | extend | models/sign_request.py:6 |
| xb_sign_rule | Tùy chỉnh Xboss | extend | models/sign_request.py:4 |
| xb_sign_mysign_companies | Tùy chỉnh Xboss | extend | models/sign_request.py:3 |
| cc1_hcm_payslip_report_mysign | Tùy chỉnh Xboss | extend | models/sign_request.py:8 |
| xb_hr_contract_mysign | Tùy chỉnh Xboss | extend | models/sign_request.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Template | `template_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | sign.template | xb_sign:72 | - |
| Email Subject | `subject` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_sign:73 | - |
| Document Name | `reference` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_sign:74 | - |
| Security Token | `access_token` | Char | Tùy chỉnh Xboss | True | True | _default_access_token | - | - | xb_sign:76 | - |
| Share Link | `share_link` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_share_link` | - | xb_sign:77 | - |
| Signers | `request_item_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | sign.request.item | xb_sign:79 | - |
| - | `state` | Selection | Tùy chỉnh Xboss | - | - | sent | - | `shared` = Shared; `sent` = Sent; `signed` = Fully Signed; `refused` = Refused; `canceled` = Canceled; `expired` = Expired | xb_sign:80 | - |
| Completed Document | `completed_document` | Binary | Tùy chỉnh Xboss | - | True | - | - | - | xb_sign:89 | - |
| Sent Requests | `nb_wait` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_stats` (lưu) | - | xb_sign:91 | - |
| Completed Signatures | `nb_closed` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_stats` (lưu) | - | xb_sign:92 | - |
| Requested Signatures | `nb_total` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_stats` (lưu) | - | xb_sign:93 | - |
| Progress | `progress` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_progress` | - | xb_sign:94 | - |
| Signature Started | `start_sign` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_progress` | - | xb_sign:95 | - |
| Integrity of the Sign request | `integrity` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_hashes` | - | xb_sign:96 | - |
| Active | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_sign:98 | - |
| Favorite of | `favorited_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_sign:99 | - |
| - | `color` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_sign:101 | - |
| - | `request_item_infos` | Binary | Tùy chỉnh Xboss | - | - | - | compute `_compute_request_item_infos` | - | xb_sign:102 | - |
| Last Action Date | `last_action_date` | Datetime | Tùy chỉnh Xboss | - | True | - | related `message_ids.create_date` | - | xb_sign:103 | - |
| Completion Date | `completion_date` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_progress` | - | xb_sign:104 | - |
| Company used for communication | `communication_company_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.company | - | res.company | xb_sign:105 | - |
| Logs | `sign_log_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | sign.log | xb_sign:107 | - |
| Tags | `template_tags` | Many2many | Tùy chỉnh Xboss | - | - | - | - | sign.template.tag | xb_sign:108 | - |
| Copy to | `cc_partner_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_cc_partners` | res.partner | xb_sign:109 | - |
| sign.message | `message` | Html | Tùy chỉnh Xboss | - | - | - | - | - | xb_sign:110 | - |
| Attachments | `attachment_ids` | Many2many | Tùy chỉnh Xboss | - | True | - | - | ir.attachment | xb_sign:112 | - |
| Completed Documents | `completed_document_attachment_ids` | Many2many | Tùy chỉnh Xboss | - | True | - | - | ir.attachment | xb_sign:113 | - |
| - | `need_my_signature` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_need_my_signature` | - | xb_sign:115 | - |
| Valid Until | `validity` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_sign:117 | - |
| Reminder | `reminder` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_reminder` (lưu) | - | xb_sign:118 | - |
| Reminder Unit | `reminder_unit` | Selection | Tùy chỉnh Xboss | - | - | days | - | `days` = Days; `hours` = Hours | xb_sign:120 | - |
| Reminder Count | `reminder_count` | Integer | Tùy chỉnh Xboss | - | - | 0 | - | - | xb_sign:121 | - |
| Last reminder | `last_reminder` | Datetime | Tùy chỉnh Xboss | - | - | lambda self: fields.Datetime.now() | - | - | xb_sign:122 | - |
| Source Request Model | `res_model` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_sign:124 | - |
| Source Request ID | `res_id` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_sign:125 | - |
| To Check | `to_check` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_sign:126 | - |
| Signature Email Template | `signature_email_template_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | mail.template | xb_sign_extend:24 | cc1_hcm_payslip_report_mysign, xb_hr_contract_mysign |
| Signature Completed Document Email Template | `signature_completed_document_email_template_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | mail.template | xb_sign_extend:25 | cc1_hcm_payslip_report_mysign |
| Parent Request | `parent_request_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | sign.request | xb_sign_rule:7 | - |
| Depend Requests | `depend_request_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | sign.request | xb_sign_rule:8 | - |
| Source Company | `res_company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.company | xb_sign_mysign_companies:6 | - |
| Copy to (Employees) | `cc_employee_private_email_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.employee | cc1_hcm_payslip_report_mysign:13 | - |
| Reminder Times | `reminder_times` | Integer | Tùy chỉnh Xboss | - | - | 0 | - | - | xb_hr_contract_mysign:10 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `access_token` | field_default | _default_access_token | xb_sign |
| `active` | field_default | True | xb_sign |
| `cc_partner_ids` | compute | ['message_follower_ids.partner_id'] | xb_sign |
| `communication_company_id` | field_default | lambda self: self.env.company | xb_sign |
| `completion_date` | compute | ['request_item_ids.state'] | xb_sign |
| `integrity` | onchange | ['progress', 'start_sign'] | xb_sign _compute_hashes |
| `integrity` | compute | - | xb_sign |
| `last_action_date` | related | message_ids.create_date | - |
| `last_reminder` | field_default | lambda self: fields.Datetime.now() | xb_sign |
| `nb_closed` | compute | ['request_item_ids.state'] | xb_sign |
| `nb_total` | compute | ['request_item_ids.state'] | xb_sign |
| `nb_wait` | compute | ['request_item_ids.state'] | xb_sign |
| `need_my_signature` | compute | ['uid'] | xb_sign |
| `progress` | compute | ['request_item_ids.state'] | xb_sign |
| `reminder` | compute | ['reminder_count', 'reminder_unit'] | xb_sign |
| `reminder_count` | field_default | - | xb_sign |
| `reminder_times` | field_default | - | xb_hr_contract_mysign |
| `reminder_unit` | field_default | days | xb_sign |
| `request_item_infos` | compute | ['request_item_ids.state', 'request_item_ids.partner_id.name'] | xb_sign |
| `res_id` | create_override | - | xb_sign |
| `res_model` | create_override | - | xb_sign |
| `share_link` | compute | ['request_item_ids.access_token'] | xb_sign |
| `start_sign` | compute | ['request_item_ids.state'] | xb_sign |
| `state` | field_default | sent | xb_sign |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_compute_hashes` | progress, start_sign | integrity | xb_sign/models/sign_request.py:343 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `share_link` | `_compute_share_link` | Không | request_item_ids.access_token | xb_sign/models/sign_request.py:191 |
| `nb_wait` | `_compute_stats` | Có | request_item_ids.state | xb_sign/models/sign_request.py:162 |
| `nb_closed` | `_compute_stats` | Có | request_item_ids.state | xb_sign/models/sign_request.py:162 |
| `nb_total` | `_compute_stats` | Có | request_item_ids.state | xb_sign/models/sign_request.py:162 |
| `progress` | `_compute_progress` | Không | request_item_ids.state | xb_sign/models/sign_request.py:169 |
| `start_sign` | `_compute_progress` | Không | request_item_ids.state | xb_sign/models/sign_request.py:169 |
| `integrity` | `_compute_hashes` | Không | - | xb_sign/models/sign_request.py:343 |
| `request_item_infos` | `_compute_request_item_infos` | Không | request_item_ids.state, request_item_ids.partner_id.name | xb_sign/models/sign_request.py:176 |
| `completion_date` | `_compute_progress` | Không | request_item_ids.state | xb_sign/models/sign_request.py:169 |
| `cc_partner_ids` | `_compute_cc_partners` | Không | message_follower_ids.partner_id | xb_sign/models/sign_request.py:186 |
| `need_my_signature` | `_compute_need_my_signature` | Không | uid | xb_sign/models/sign_request.py:147 |
| `reminder` | `_compute_reminder` | Có | reminder_count, reminder_unit | xb_sign/models/sign_request.py:129 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Resend | `send_signature_accesses` | object | - | - | - | xb_sign |
| Download | `get_completed_document` | object | - | - | - | xb_sign |
| Stop Sharing | `unlink` | object | state != 'shared' | - | - | xb_sign |
| Download | `get_completed_document` | object | state != 'signed' | - | - | xb_sign |
| sign | `go_to_signable_document` | object | not need_my_signature or state != 'sent' | - | - | xb_sign |
| Resend | `send_signature_accesses` | object | state != 'sent' or create_uid != uid | xb_sign.group_sign_user | - | xb_sign |
| Resend | `send_signature_accesses` | object | state != 'sent' or create_uid == uid | xb_sign.group_sign_manager | - | xb_sign |
| Preview | `go_to_document` | object | - | - | - | xb_sign |
| Download Document | `get_completed_document` | object | state != 'signed' | - | - | xb_sign |
| Cancel | `cancel` | object | state not in ('sent', 'signed') | - | This will keep all the already completed signature of this request and disable every sent access, are you sure? | xb_sign |
| Sign Now | `go_to_signable_document` | object | not share_link | - | - | xb_sign |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_mail_render_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign_extend | Tùy chỉnh Xboss | models/sign_request.py:50 | Không | - | - | - | - | - | - | - |
| 2 | cc1_hcm_payslip_report_mysign | Tùy chỉnh Xboss | models/sign_request.py:15 | Có | 0/2 | - | - | - | - | Employee not found | - |
| 3 | xb_hr_contract_mysign | Tùy chỉnh Xboss | models/sign_request.py:46 | Có | 0/2 | - | - | - | - | Employee not found | - |

### `_get_sign_request_mail_from`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign_extend | Tùy chỉnh Xboss | models/sign_request.py:27 | Không | - | - | - | - | - | - | - |
| 2 | xb_sign_extend | Tùy chỉnh Xboss | models/sign_request.py:78 | Không | - | - | - | - | - | - | **ghi đè không super** |
| 3 | hotfix_xb_sign_extend | Tùy chỉnh Xboss | models/sign_request.py:6 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_send_refused_mail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:376 | Không | - | - | - | - | - | - | gọi _message_send_mail |
| 2 | xb_sign_extend | Tùy chỉnh Xboss | models/sign_request.py:46 | Có | 1/0 | - | - | - | - | - | gọi _get_sign_request_mail_from |
| 3 | xb_sign_mysign | Tùy chỉnh Xboss | models/sign_request.py:38 | Có | 4/0 | - | - | - | - | - | ref xb_sign_mysign.sign_item_role_mysign_employee |

### `_get_cc_partners`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:506 | Không | - | - | - | - | - | - | - |
| 2 | cc1_hcm_payslip_report_mysign | Tùy chỉnh Xboss | models/sign_request.py:29 | Có | 0/2 | - | - | - | - | - | - |

### `_get_completed_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:772 | Không | - | - | - | - | - | The completed document cannot be created because the sign request is not fully signed | gọi _generate_pdf |
| 2 | xb_sign_mysign | Tùy chỉnh Xboss | models/sign_request.py:22 | Có | 3/0 | - | - | - | - | - | - |

### `_get_sign_completed_document_mail_message`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:526 | Không | - | - | - | - | - | - | - |
| 2 | xb_sign_extend | Tùy chỉnh Xboss | models/sign_request.py:73 | Có | 0/1 | - | - | - | - | - | - |

### `_get_sign_completed_document_mail_subject`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:530 | Không | - | - | - | - | - | - | - |
| 2 | xb_sign_extend | Tùy chỉnh Xboss | models/sign_request.py:68 | Có | 0/1 | - | - | - | - | - | - |

### `_get_sign_completed_mail_render_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:510 | Không | - | - | - | - | - | - | - |
| 2 | cc1_hcm_payslip_report_mysign | Tùy chỉnh Xboss | models/sign_request.py:42 | Có | 1/2 | employee, net_salary, payslip_month | - | - | - | - | - |

### `_get_sign_request_mail_message`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:851 | Không | - | - | - | - | - | - | - |
| 2 | xb_sign_extend | Tùy chỉnh Xboss | models/sign_request.py:62 | Có | 0/2 | - | - | - | - | - | gọi _get_mail_render_context |

### `_get_sign_request_mail_subject`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:844 | Không | - | - | - | - | - | - | - |
| 2 | xb_sign_extend | Tùy chỉnh Xboss | models/sign_request.py:56 | Có | 0/2 | - | - | - | - | - | gọi _get_mail_render_context |

### `_on_request_expired`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign_extend | Tùy chỉnh Xboss | models/sign_request.py:33 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_contract_mysign | Tùy chỉnh Xboss | models/sign_request.py:40 | Có | 1/0 | - | - | - | - | - | gọi _push_expired_notification |

### `_send_completed_document_mail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:533 | Không | - | - | - | - | - | - | gọi _get_sign_completed_document_mail_message,_get_sign_completed_document_mail_subject,_get_sign_completed_mail_render_context |
| 2 | xb_sign_extend | Tùy chỉnh Xboss | models/sign_request.py:42 | Có | 1/0 | - | - | - | - | - | gọi _get_sign_request_mail_from |

### `go_to_signable_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:277 | Không | - | - | - | - | 2 | - | mở ir.actions.client |
| 2 | xb_sign_mysign | Tùy chỉnh Xboss | models/sign_request.py:9 | Có | 0/4 | - | - | - | 1 | - | - |

### `send_signature_accesses`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:404 | Không | - | last_reminder | - | - | - | - | - |
| 2 | xb_hr_contract_mysign | Tùy chỉnh Xboss | models/sign_request.py:64 | Có | 0/2 | reminder_times | - | - | - | - | - |

### `_can_sign`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign_rule | Tùy chỉnh Xboss | models/sign_request.py:27 | Không | - | - | - | - | - | - | - |

### `_check_is_encrypted`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:457 | Không | - | - | - | - | - | - | - |

### `_check_senders_validity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:225 | Không | - | - | - | - | - | Please configure senders'(%s) email addresses | - |

### `_check_signers_partners_validity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:238 | Không | - | - | - | - | - | A shared sign request should only have one signer with an empty partner; A non-shared sign request's should not have any signer with an empty partner | - |

### `_check_signers_roles_validity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:230 | Không | - | - | - | - | 1 | You must specify one signer for each role of your sign template | ref xb_sign.sign_item_role_default |

### `_compute_cc_partners`
Decorator: `api.depends('message_follower_ids.partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:186 | Không | - | cc_partner_ids | - | - | - | - | - |

### `_compute_hashes`
Decorator: `api.onchange('progress', 'start_sign')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:343 | Không | - | integrity | - | - | - | - | - |

### `_compute_need_my_signature`
Decorator: `api.depends_context('uid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:147 | Không | - | need_my_signature | - | - | - | - | - |

### `_compute_progress`
Decorator: `api.depends('request_item_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:169 | Không | - | completion_date, progress, start_sign | - | - | - | - | - |

### `_compute_reminder`
Decorator: `api.depends('reminder_count', 'reminder_unit')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:129 | Không | - | reminder | - | - | - | - | - |

### `_compute_request_item_infos`
Decorator: `api.depends('request_item_ids.state', 'request_item_ids.partner_id.name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:176 | Không | - | request_item_infos | - | - | - | - | - |

### `_compute_share_link`
Decorator: `api.depends('request_item_ids.access_token')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:191 | Không | - | share_link | - | - | 1 | - | - |

### `_compute_stats`
Decorator: `api.depends('request_item_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:162 | Không | - | nb_closed, nb_total, nb_wait | - | - | - | - | - |

### `_cron_reminder`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:413 | Không | - | state | - | 1 | - | - | - |

### `_default_access_token`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:63 | Không | - | - | - | - | - | - | - |

### `_expand_states`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:66 | Không | - | - | - | - | - | - | - |

### `_generate_completed_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:783 | Không | - | completed_document, completed_document_attachment_ids | tạo ir.attachment; tạo ir.attachment | - | 1 | - | ref base.public_user; gọi _get_completed_document |

### `_generate_pdf`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:603 | Không | - | - | - | - | - | ERROR: Invalid PDF file!; There was an issue downloading your document. Please contact an administrator.; There was an issue downloading your document. Please contact an administrator.; There was an i | gọi _get_displayed_text,_get_font,_get_normal_font_size,get_page_size |

### `_get_depend_template_rules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign_rule | Tùy chỉnh Xboss | models/sign_request.py:10 | Không | - | - | - | - | - | - | - |

### `_get_displayed_text`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:564 | Không | - | - | - | - | - | - | - |

### `_get_extra_attachments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign_mysign | Tùy chỉnh Xboss | models/sign_request.py:34 | Không | - | - | - | - | - | - | - |

### `_get_final_recipients`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:246 | Không | - | - | - | - | - | - | - |

### `_get_font`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:553 | Không | - | - | - | - | 1 | - | - |

### `_get_mail_link`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:69 | Không | - | - | - | - | - | - | - |

### `_get_next_sign_request_items`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:251 | Không | - | - | - | - | - | - | - |

### `_get_normal_font_size`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:561 | Không | - | - | - | - | - | - | - |

### `_get_sign_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign_rule | Tùy chỉnh Xboss | models/sign_request.py:18 | Không | - | - | - | - | 1 | - | - |

### `_inverse_reminder`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:133 | Không | - | reminder_count, reminder_unit | - | - | - | - | - |

### `_message_send_mail`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:818 | Không | - | - | tạo mail.mail | - | 2 | - | - |

### `_push_expired_notification`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_contract_mysign | Tùy chỉnh Xboss | models/sign_request.py:12 | Không | - | - | - | - | 1 | - | message_post |

### `_refuse`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:354 | Không | - | state | - | - | 1 | This sign request cannot be refused | activity_unlink; gọi _check_senders_validity,_send_refused_mail,write |

### `_schedule_activity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:837 | Không | - | - | - | - | - | - | activity_schedule |

### `_search_need_my_signature`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:153 | Không | - | - | - | - | - | - | - |

### `_send_completed_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:476 | Không | - | - | - | - | 1 | The sign request has not been fully signed | message_post; gọi _check_senders_validity,_generate_completed_document,_get_cc_partners,_send_completed_document_mail |

### `_sign`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:439 | Không | - | to_check, state | - | - | - | This sign request cannot be signed | message_post; gọi _check_is_encrypted,_send_completed_document,write |

### `cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:465 | Không | - | access_token, state | tạo sign.log | - | 2 | - | activity_unlink; gọi _default_access_token |

### `copy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:212 | Có | 3/2 | - | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:198 | Có | 0/4 | template_tags, res_id, res_model | tạo ?; tạo sign.log | - | 1 | A valid sign request needs at least one sign request item | - |

### `get_completed_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:310 | Không | - | - | - | - | - | You should select at least one document to download. | mở ir.actions.act_url,ir.actions.act_url |

### `get_page_size`
Decorator: `staticmethod`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:595 | Không | - | - | - | - | - | - | - |

### `go_to_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:260 | Không | - | - | - | - | - | - | mở ir.actions.client |

### `open_logs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:332 | Không | - | - | - | - | - | - | mở sign.log |

### `open_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:300 | Không | - | - | - | - | - | - | mở sign.template |

### `toggle_active`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:221 | Có | 1/0 | - | - | - | - | - | - |

### `toggle_favorited`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/sign_request.py:350 | Không | - | favorited_ids | - | - | - | - | gọi write |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign_extend | Tùy chỉnh Xboss | models/sign_request.py:36 | Có | 0/2 | - | - | - | - | - | gọi _on_request_expired |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| xb_sign_extend | models/sign_request.py:19 | `OriginalSignRequest` | `_message_send_mail` | `_message_send_mail` | sign.request |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| sign_request_action | Documents | kanban,tree,form,activity | - | {'search_default_my_docs': 1, 'search_default_my_sign_request': 1} | xb_sign |
| sign_request_waiting_for_me_action | Waiting for me | kanban,tree,form,activity | [('request_item_ids.partner_id.user_ids', 'in', uid)] | {'search_default_waiting_for_me': 1} | xb_sign |
| sign_request_my_requests_action | My requests | kanban,tree,form,activity | ['\|', ('create_uid', '=', uid), ('request_item_ids.partner_id.user_ids', 'in', uid)] | - | xb_sign |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| sign_request_documents | All documents | sign_request_menu | - | xb_sign |
| sign_request_waiting_for_me | Waiting for me | sign_request_menu | - | xb_sign |
| sign_request_my_requests | My requests | sign_request_menu | - | xb_sign |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_sign_request_print_logs | Activity Logs | qweb-pdf | xb_sign.sign_request_logs_user | - | xb_sign |

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| sign_reminder_cron | Sign: Send mail reminder | 1 hours | - | model._cron_reminder() | xb_sign |

## Hành động tự động

không có

## Server action

không có

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| ir_rule_sign_request_group_sign_manager | sign.request: group_sign_manager: Create and manage sign requests | [(1, '=', 1)] | ['xb_sign.group_sign_manager'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'True'} | xb_sign |
| ir_rule_sign_request_group_sign_user_create | sign.request: group_sign_user: Create sign requests | [(1, '=', 1)] | ['xb_sign.group_sign_user'] | {'read': 'False', 'write': 'False', 'create': 'True', 'unlink': 'False'} | xb_sign |
| ir_rule_sign_request_group_sign_user_sender | sign.request: group_sign_user: sender: Manage sign requests | [('create_uid', '=', user.id)] | ['xb_sign.group_sign_user'] | {'read': 'True', 'write': 'True', 'create': 'False', 'unlink': 'True'} | xb_sign |
| ir_rule_sign_request_group_sign_user_signer_follower | sign.request: group_sign_user: signer,follower: Manage sign requests | ['\|', ('message_partner_ids','in', user.partner_id.ids), ('request_item_ids.partner_id', 'in', user.partner_id.ids)] | ['xb_sign.group_sign_user'] | {'read': 'True', 'write': 'True', 'create': 'False', 'unlink': 'False'} | xb_sign |
| ir_rule_sign_request_group_sign_user_sender_state | sign.request: group_sign_user: sender: Manage sign requests by state | [('create_uid', '=', user.id), ('state','!=','signed')] | ['xb_sign.group_sign_user'] | {'read': 'True', 'write': 'True', 'create': 'False', 'unlink': 'True'} | xb_sign_mysign |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `group_sign_user` | RWCD | xb_sign |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_sign.group_sign_user` | User: Own Templates | base.group_user |
| `xb_sign.group_sign_manager` | Administrator | xb_sign.group_sign_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_sign/models/sign_request.py:413 _cron_reminder | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | xb_sign_extend/models/sign_request.py:78 _get_sign_request_mail_from | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_sign_extend/models/sign_request.py:6 _get_sign_request_mail_from | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| monkey_patch | Cao | xb_sign_extend/models/sign_request.py:19 | Gán thay hàm OriginalSignRequest._message_send_mail = _message_send_mail: thay toàn bộ hàm, không theo thứ tự kế thừa |
| sudo | Trung bình | xb_sign/models/sign_request.py:191 _compute_share_link | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_sign/models/sign_request.py:198 create | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_sign/models/sign_request.py:230 _check_signers_roles_validity | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_sign/models/sign_request.py:230 _check_signers_roles_validity | Tham chiếu cứng: xb_sign.sign_item_role_default |
| sudo | Trung bình | xb_sign/models/sign_request.py:277 go_to_signable_document | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_sign_mysign/models/sign_request.py:9 go_to_signable_document | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_sign/models/sign_request.py:354 _refuse | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_sign_mysign/models/sign_request.py:38 _send_refused_mail | Tham chiếu cứng: xb_sign_mysign.sign_item_role_mysign_employee |
| sudo | Trung bình | xb_sign/models/sign_request.py:465 cancel | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_sign/models/sign_request.py:476 _send_completed_document | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_sign/models/sign_request.py:553 _get_font | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_sign/models/sign_request.py:783 _generate_completed_document | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_sign/models/sign_request.py:783 _generate_completed_document | Tham chiếu cứng: base.public_user |
| sudo | Trung bình | xb_sign/models/sign_request.py:818 _message_send_mail | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_sign_rule/models/sign_request.py:18 _get_sign_url | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_contract_mysign/models/sign_request.py:12 _push_expired_notification | Chạy quyền hệ thống (1 chỗ) |
| sensitive_button_no_group | Trung bình | xb_sign/views/sign_request_views.xml sign_request_view_tree | Nút Stop Sharing (unlink) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_sign/views/sign_request_views.xml sign_request_view_form | Nút Cancel (cancel) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | xb_sign/models/sign_request.py:73 | Trường subject không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_request.py:76 | Trường access_token không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_request.py:89 | Trường completed_document không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_request.py:91 | Trường nb_wait không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_request.py:92 | Trường nb_closed không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_request.py:93 | Trường nb_total không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_request.py:95 | Trường start_sign không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_request.py:104 | Trường completion_date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_request.py:105 | Trường communication_company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_request.py:110 | Trường message không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_request.py:111 | Trường message_cc không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_request.py:112 | Trường attachment_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_request.py:113 | Trường completed_document_attachment_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_request.py:122 | Trường last_reminder không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_request.py:124 | Trường res_model không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_request.py:125 | Trường res_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/sign_request.py:126 | Trường to_check không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign_extend/models/sign_request.py:24 | Trường signature_email_template_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign_extend/models/sign_request.py:25 | Trường signature_completed_document_email_template_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign_rule/models/sign_request.py:7 | Trường parent_request_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign_rule/models/sign_request.py:8 | Trường depend_request_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign_mysign_companies/models/sign_request.py:6 | Trường res_company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_payslip_report_mysign/models/sign_request.py:13 | Trường cc_employee_private_email_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_contract_mysign/models/sign_request.py:10 | Trường reminder_times không có trên view nào đã quét |
| cron | Thông tin | xb_sign/data/sign_data.xml | Cron Sign: Send mail reminder (1 hours) |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: oris_hub

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Resend

- Điểm vào: Resend (hàm send_signature_accesses)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_sign (models/sign_request.py:404), Tùy chỉnh Xboss, không gọi super
  2. xb_hr_contract_mysign (models/sign_request.py:64), Tùy chỉnh Xboss, gọi super
- Trường được gán: last_reminder; reminder_times
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### sign

- Điểm vào: sign (hàm go_to_signable_document)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_sign (models/sign_request.py:277), Tùy chỉnh Xboss, không gọi super
  2. xb_sign_mysign (models/sign_request.py:9), Tùy chỉnh Xboss, gọi super
- Chạy quyền hệ thống (sudo) ở: xb_sign:277, xb_sign_mysign:9
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Download

- Điểm vào: Download (hàm get_completed_document)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_sign (models/sign_request.py:310), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: You should select at least one document to download.
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Cancel

- Điểm vào: Cancel (hàm cancel)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_sign (models/sign_request.py:465), Tùy chỉnh Xboss, không gọi super
- Tạo bản ghi: sign.log
- Tác động phụ: activity_unlink
- Hàm phụ được gọi: _default_access_token
- Chạy quyền hệ thống (sudo) ở: xb_sign:465
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Preview

- Điểm vào: Preview (hàm go_to_document)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_sign (models/sign_request.py:260), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_sign (models/sign_request.py:198), Tùy chỉnh Xboss, gọi super
- Trường được gán: template_tags
- Tạo bản ghi: sign.log
- Báo lỗi: A valid sign request needs at least one sign request item
- Chạy quyền hệ thống (sudo) ở: xb_sign:198
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
