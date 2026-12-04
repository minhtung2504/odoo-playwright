# Hồ sơ kỹ thuật: `res.partner`

Mô tả: Partner  
Loại: model  
Kế thừa: `format.address.mixin`, `avatar.mixin`, `mail.activity.mixin`, `mail.thread.blacklist`, `mail.thread.phone`, `website.published.multi.mixin`  
Thuộc tính: _description=Partner, _order=complete_name ASC, id DESC, _rec_names_search=['complete_name', 'email', 'ref', 'vat', 'company_registry'], _check_company_auto=True

## Số liệu

- Trường: 234 (Xboss 105, chuẩn bị sửa 14)
- Hàm: 295 (ghi đè hàm chuẩn 16, ghi đè không gọi super 3)
- Nút: 40 (Xboss 18); báo cáo 1; cron 2; record rule 2
- Phát hiện: {'Cao': 10, 'Trung bình': 25, 'Thấp': 17, 'Thông tin': 28}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| base | Chuẩn Odoo | define | models/res_partner.py:177 |
| base | Chuẩn Odoo | extend | populate/res_partner.py:11 |
| web | Chuẩn Odoo | extend | models/res_partner.py:43 |
| xb_base | Tùy chỉnh Xboss | extend | models/res_partner.py:5 |
| xb_users | Tùy chỉnh Xboss | extend | models/res_partner.py:4 |
| bus | Chuẩn Odoo | extend | models/res_partner.py:6 |
| base_geolocalize | Chuẩn Odoo | extend | models/res_partner.py:8 |
| mail | Chuẩn Odoo | extend | models/res_partner.py:11 |
| mail | Chuẩn Odoo | extend | models/discuss/res_partner.py:7 |
| ai | Tùy chỉnh Xboss | extend | models/res_partner.py:5 |
| auth_signup | Chuẩn Odoo | extend | models/res_partner.py:24 |
| calendar | Chuẩn Odoo | extend | models/res_partner.py:9 |
| fleet | Chuẩn Odoo | extend | models/res_partner.py:7 |
| mail_push | Tùy chỉnh Xboss | extend | models/res_partner.py:5 |
| phone_validation | Chuẩn Odoo | extend | models/res_partner.py:7 |
| product | Chuẩn Odoo | extend | models/res_partner.py:7 |
| sales_team | Chuẩn Odoo | extend | models/res_partner.py:7 |
| xb_inter_company_base | Tùy chỉnh Xboss | extend | models/res_partner.py:4 |
| xb_web_map | Tùy chỉnh Xboss | extend | models/res_partner.py:10 |
| advanced_company_tax_vietnam | Tùy chỉnh Xboss | extend | models/res_partner.py:16 |
| hr | Chuẩn Odoo | extend | models/res_partner.py:7 |
| portal | Chuẩn Odoo | extend | models/res_partner.py:7 |
| sms | Chuẩn Odoo | extend | models/res_partner.py:7 |
| survey | Chuẩn Odoo | extend | models/res_partner.py:7 |
| xb_partner | Tùy chỉnh Xboss | extend | models/res_partner.py:73 |
| xb_qweb_templates | Tùy chỉnh Xboss | extend | models/res_partner.py:4 |
| cc1_partner | Tùy chỉnh Xboss | extend | models/res_partner.py:4 |
| hr_holidays | Chuẩn Odoo | extend | models/res_partner.py:8 |
| payment | Chuẩn Odoo | extend | models/res_partner.py:6 |
| xb_hr_employee_relative | Tùy chỉnh Xboss | extend | models/res_partner.py:5 |
| xb_knowledge | Tùy chỉnh Xboss | extend | models/res_partner.py:7 |
| xb_partner_dob | Tùy chỉnh Xboss | extend | models/res_partner.py:4 |
| xb_partner_extend | Tùy chỉnh Xboss | extend | models/res_partner.py:4 |
| xb_partner_type | Tùy chỉnh Xboss | extend | models/res_partner.py:10 |
| xb_sign | Tùy chỉnh Xboss | extend | models/res_partner.py:7 |
| account | Chuẩn Odoo | extend | models/partner.py:336 |
| crm | Chuẩn Odoo | extend | models/res_partner.py:9 |
| project | Chuẩn Odoo | extend | models/res_partner.py:9 |
| stock | Chuẩn Odoo | extend | models/res_partner.py:8 |
| vehicle_booking | Tùy chỉnh Xboss | extend | models/res_partner.py:5 |
| website | Chuẩn Odoo | extend | models/res_partner.py:8 |
| xb_helpdesk | Tùy chỉnh Xboss | extend | models/res_partner.py:5 |
| xb_mysign | Tùy chỉnh Xboss | extend | models/res_partner.py:4 |
| purchase | Chuẩn Odoo | extend | models/res_partner.py:9 |
| website_construction_project_page | Tùy chỉnh Xboss | extend | models/res_partner.py:20 |
| xb_account_base | Tùy chỉnh Xboss | extend | models/res_partner.py:5 |
| xb_account_followup | Tùy chỉnh Xboss | extend | models/res_partner.py:10 |
| xb_hr_recruitment | Tùy chỉnh Xboss | extend | models/res_partner.py:4 |
| xb_partner_account | Tùy chỉnh Xboss | extend | models/res_partner.py:4 |
| xb_project_issue | Tùy chỉnh Xboss | extend | models/res_partner.py:3 |
| purchase_stock | Chuẩn Odoo | extend | models/res_partner.py:10 |
| sale | Chuẩn Odoo | extend | models/res_partner.py:8 |
| ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | extend | models/res_partner.py:6 |
| machine_repair_management | Tùy chỉnh Xboss | extend | models/res_partner.py:7 |
| xb_account_followup_sale | Tùy chỉnh Xboss | extend | models/res_partner.py:5 |
| xb_loan_management | Tùy chỉnh Xboss | extend | models/res_partner.py:4 |
| construction_contracting_change_order | Tùy chỉnh Xboss | extend | models/res_partner.py:7 |
| odoo_contact_approval | Tùy chỉnh Xboss | extend | models/res_partner.py:26 |
| xb_account_reports | Tùy chỉnh Xboss | extend | models/res_partner.py:4 |
| xb_foreign_trade | Tùy chỉnh Xboss | extend | models/res_partner.py:5 |
| cc1_frm | Tùy chỉnh Xboss | extend | models/res_partner.py:3 |
| xb_partner_patch_upgrade | Tùy chỉnh Xboss | extend | models/res_partner.py:4 |
| construction_contracting_issue_tracking | Tùy chỉnh Xboss | extend | models/res_partner.py:5 |
| project_request_for_information | Tùy chỉnh Xboss | extend | models/res_partner.py:5 |
| hotfix_cc1_hcm_4 | Tùy chỉnh Xboss | extend | models/res_partner.py:12 |
| cc1_hr_transfer | Tùy chỉnh Xboss | extend | models/res_partner.py:3 |
| l10n_vn_xb_edi | Tùy chỉnh Xboss | extend | models/res_partner.py:4 |
| l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | extend | models/res_partner.py:4 |
| hotfix_sinvoice_4 | Tùy chỉnh Xboss | extend | models/res_partner.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Chuẩn Odoo | - | - | - | - | - | base:209 | mail, account |
| Complete Name | `complete_name` | Char | Chuẩn bị ghi đè | - | - | - | compute `_compute_complete_name` (lưu) | - | base:210 | xb_partner |
| - | `date` | Date | Chuẩn Odoo | - | - | - | - | - | base:211 | - |
| - | `title` | Many2one | Chuẩn Odoo | - | - | - | - | res.partner.title | base:212 | - |
| Related Company | `parent_id` | Many2one | Chuẩn bị ghi đè | - | - | - | - | res.partner | base:213 | mail, xb_partner_type |
| Parent name | `parent_name` | Char | Chuẩn Odoo | - | True | - | related `parent_id.name` | - | base:214 | - |
| Contact | `child_ids` | One2many | Chuẩn bị ghi đè | - | - | - | - | res.partner | base:215 | xb_partner |
| Reference | `ref` | Char | Chuẩn bị ghi đè | - | - | - | - | - | base:216 | xb_partner |
| Language | `lang` | Selection | Chuẩn Odoo | - | - | - | - | `_lang_get` | base:217 | - |
| - | `active_lang_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_active_lang_count` | - | base:219 | - |
| Timezone | `tz` | Selection | Chuẩn Odoo | - | - | lambda self: self._context.get('tz') | - | `_tz_get` | base:220 | - |
| Timezone offset | `tz_offset` | Char | Chuẩn Odoo | - | - | - | compute `_compute_tz_offset` | - | base:225 | - |
| Salesperson | `user_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_user_id` (lưu) | res.users | base:226 | mail |
| Tax ID | `vat` | Char | Chuẩn Odoo | - | - | - | - | - | base:232 | mail |
| Partner with same Tax ID | `same_vat_partner_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_same_vat_partner_id` | res.partner | base:233 | - |
| Partner with same Company Registry | `same_company_registry_partner_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_same_vat_partner_id` | res.partner | base:234 | - |
| Company ID | `company_registry` | Char | Chuẩn Odoo | - | False | - | compute `_compute_company_registry` (lưu) | - | base:235 | - |
| Banks | `bank_ids` | One2many | Chuẩn bị ghi đè | - | - | - | - | res.partner.bank | base:237 | xb_partner |
| Website Link | `website` | Char | Chuẩn Odoo | - | - | - | - | - | base:238 | - |
| Notes | `comment` | Html | Chuẩn Odoo | - | - | - | - | - | base:239 | - |
| Tags | `category_id` | Many2many | Chuẩn Odoo | - | - | _default_category | - | res.partner.category | base:241 | - |
| - | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | base:243 | - |
| - | `employee` | Boolean | Chuẩn Odoo | - | - | - | - | - | base:244 | - |
| Job Position | `function` | Char | Chuẩn Odoo | - | - | - | - | - | base:245 | - |
| Address Type | `type` | Selection | Chuẩn Odoo | - | - | contact | - | `contact` = Contact; `invoice` = Invoice Address; `delivery` = Delivery Address; `other` = Other Address | base:246 | - |
| - | `street` | Char | Chuẩn Odoo | - | - | - | - | - | base:258 | - |
| - | `street2` | Char | Chuẩn Odoo | - | - | - | - | - | base:259 | - |
| - | `zip` | Char | Chuẩn Odoo | - | - | - | - | - | base:260 | - |
| - | `city` | Char | Chuẩn Odoo | - | - | - | - | - | base:261 | - |
| State/Province | `state_id` | Many2one | Chuẩn bị ghi đè | - | - | - | - | res.country.state | base:262 | xb_partner |
| Country | `country_id` | Many2one | Chuẩn bị ghi đè | - | - | _get_default_country | - | res.country | base:263 | xb_partner |
| Country Code | `country_code` | Char | Chuẩn Odoo | - | - | - | related `country_id.code` | - | base:264 | - |
| Geo Latitude | `partner_latitude` | Float | Chuẩn Odoo | - | - | - | - | - | base:265 | - |
| Geo Longitude | `partner_longitude` | Float | Chuẩn Odoo | - | - | - | - | - | base:266 | - |
| - | `email` | Char | Chuẩn bị ghi đè | - | - | - | - | - | base:267 | mail, xb_partner |
| Formatted Email | `email_formatted` | Char | Chuẩn Odoo | - | - | - | compute `_compute_email_formatted` | - | base:268 | - |
| - | `phone` | Char | Chuẩn Odoo | - | - | - | - | - | base:271 | mail |
| - | `mobile` | Char | Chuẩn Odoo | - | - | - | - | - | base:272 | - |
| Is Commercial Partner | `is_company` | Boolean | Chuẩn bị ghi đè | - | - | False | - | - | base:273 | xb_partner |
| - | `is_public` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_public` | - | base:275 | - |
| Industry | `industry_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.partner.industry | base:276 | - |
| Usage | `company_type` | Selection | Chuẩn bị ghi đè | - | - | - | compute `_compute_company_type` (lưu) | `person` = Individual; `company` = Company | base:278 | xb_partner, hotfix_cc1_hcm_4 |
| Company | `company_id` | Many2one | Chuẩn bị ghi đè | - | - | - | - | res.company | base:281 | cc1_hr_transfer |
| Color Index | `color` | Integer | Chuẩn Odoo | - | - | 0 | - | - | base:282 | - |
| Users | `user_ids` | One2many | Chuẩn Odoo | - | - | - | - | res.users | base:283 | - |
| Share Partner | `partner_share` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_partner_share` (lưu) | - | base:284 | - |
| Complete Address | `contact_address` | Char | Chuẩn bị ghi đè | - | - | - | compute `_compute_contact_address` (lưu) | - | base:288 | xb_partner |
| Commercial Entity | `commercial_partner_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_commercial_partner` (lưu) | res.partner | base:291 | - |
| Company Name Entity | `commercial_company_name` | Char | Chuẩn Odoo | - | - | - | compute `_compute_commercial_company_name` (lưu) | - | base:295 | - |
| Company Name | `company_name` | Char | Chuẩn Odoo | - | - | - | - | - | base:297 | - |
| - | `barcode` | Char | Chuẩn Odoo | - | - | - | - | - | base:298 | - |
| - | `self` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_get_ids` | _name | base:301 | - |
| IM Status | `im_status` | Char | Chuẩn Odoo | - | - | - | compute `_compute_im_status` | - | bus:9 | - |
| Geolocation Date | `date_localization` | Date | Chuẩn Odoo | - | - | - | - | - | base_geolocalize:11 | - |
| Inlined Complete Address | `contact_address_inline` | Char | Chuẩn Odoo | - | - | - | compute `_compute_contact_address_inline` | - | mail:27 | - |
| - | `starred_message_ids` | Many2many | Chuẩn Odoo | - | - | - | - | mail.message | mail:28 | - |
| Channels | `channel_ids` | Many2many | Chuẩn Odoo | - | - | - | - | discuss.channel | mail:10 | - |
| - | `agent_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | ai.agent | ai:8 | - |
| - | `signup_token` | Char | Chuẩn Odoo | - | - | - | compute `_compute_token` | - | auth_signup:27 | - |
| Signup Token Type | `signup_type` | Char | Chuẩn Odoo | - | - | - | - | - | auth_signup:28 | - |
| - | `signup_expiration` | Datetime | Chuẩn Odoo | - | - | - | - | - | auth_signup:29 | - |
| Signup Token is Valid | `signup_valid` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_signup_valid` | - | auth_signup:30 | - |
| Signup URL | `signup_url` | Char | Chuẩn Odoo | - | - | - | compute `_compute_signup_url` | - | auth_signup:31 | - |
| # Meetings | `meeting_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_meeting_count` | - | calendar:12 | - |
| Meetings | `meeting_ids` | Many2many | Chuẩn Odoo | - | - | - | - | calendar.event | calendar:13 | - |
| Last notification marked as read from base Calendar | `calendar_last_notif_ack` | Datetime | Chuẩn Odoo | - | - | fields.Datetime.now | - | - | calendar:16 | - |
| Plan To Change Car | `plan_to_change_car` | Boolean | Chuẩn Odoo | - | - | False | - | - | fleet:10 | - |
| Plan To Change Bike | `plan_to_change_bike` | Boolean | Chuẩn Odoo | - | - | False | - | - | fleet:11 | - |
| Device identities | `device_identity_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | mail_push.device | mail_push:8 | - |
| Pricelist | `property_product_pricelist` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_product_pricelist` | product.pricelist | product:11 | - |
| Sales Team | `team_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_team_id` (lưu) | crm.team | sales_team:10 | crm |
| Mapping Address | `mapping_address` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_mapping_address` | - | xb_web_map:13 | - |
| - | `failed_coordinate_filling_times` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_web_map:15 | - |
| Employees | `employee_ids` | One2many | Chuẩn Odoo | - | - | - | - | hr.employee | hr:10 | - |
| - | `employees_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_employees_count` | - | hr:13 | - |
| Certifications Count | `certifications_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_certifications_count` | - | survey:10 | - |
| Company Certifications Count | `certifications_company_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_certifications_company_count` | - | survey:11 | - |
| Citizen ID | `citizen_identification` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_partner:79 | - |
| Citizen Card's Issue Date | `citizen_issue_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_partner:80 | - |
| Citizen card's expiry date | `citizen_expiry_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_partner:81 | xb_partner_patch_upgrade |
| Identification Place | `identification_place` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_partner:82 | - |
| Birthday | `birthday` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_partner:83 | - |
| Street | `street_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.street | xb_partner:84 | - |
| District | `district_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.district | xb_partner:85 | - |
| Ward | `ward_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.ward | xb_partner:86 | - |
| Rep Name | `represent` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_partner:87 | - |
| Commercial Transactions | `commercial_transactions_ok` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_commercial_transactions` (lưu) | - | xb_partner:88 | - |
| Phone Number Sanitized | `sanitized_phone` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_sanitized_phone` (lưu) | - | xb_partner:91 | - |
| Mobile Number Sanitized | `sanitized_mobile` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_sanitized_mobile` (lưu) | - | xb_partner:92 | - |
| Subsidiaries & Affiliated Companies | `subsidiaries_affiliated_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_partner:116 | - |
| - | `contact_address_html` | Html | Tùy chỉnh Xboss | - | - | - | compute `_compute_no_store_contact_address` | - | xb_partner:126 | - |
| Phone Display | `phone_display` | Html | Tùy chỉnh Xboss | - | - | - | compute `_compute_phone_display` | - | xb_partner:127 | - |
| Not Display Address | `not_display_address` | Char | Tùy chỉnh Xboss | - | - | - | related `country_id.not_display_address` | - | xb_partner:128 | - |
| Display Address | `display_address` | Char | Tùy chỉnh Xboss | - | - | - | related `country_id.display_address` | - | xb_partner:129 | - |
| Fax | `fax` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_partner:130 | - |
| Default Image Path | `default_image_path` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_default_image_path` (lưu) | - | xb_partner:131 | - |
| Parent Image Path | `default_parent_image_path` | Char | Tùy chỉnh Xboss | - | - | - | related `parent_id.default_image_path` | - | xb_partner:132 | - |
| Delivery Instructions | `delivery_instructions` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_qweb_templates:8 | - |
| Phone Extension | `phone_extension` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_partner:7 | - |
| Facebook URL | `facebook_url` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_partner:9 | - |
| Facebook Name | `facebook_name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_partner:10 | - |
| Linkedin URL | `linkedin_url` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_partner:11 | - |
| Linkedin Name | `linkedin_name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_partner:12 | - |
| Zalo URL | `zalo_url` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_partner:13 | - |
| Payment Tokens | `payment_token_ids` | One2many | Chuẩn Odoo | - | - | - | - | payment.token | payment:9 | - |
| Payment Token Count | `payment_token_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_payment_token_count` | - | payment:11 | - |
| Employee Relatives | `employee_relative_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.employee.relative | xb_hr_employee_relative:8 | - |
| Relative Employees | `relative_employee_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_relative_employee_ids` (lưu) | hr.employee | xb_hr_employee_relative:9 | - |
| Is Employee Relative | `is_employee_relative` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_employee_relative` (lưu) | - | xb_hr_employee_relative:12 | - |
| Day of Birth | `dyob` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_yy_mm_of_birth` (lưu) | - | xb_partner_dob:11 | - |
| Month of Birth | `mob` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_yy_mm_of_birth` (lưu) | - | xb_partner_dob:15 | - |
| Year of Birth | `yob` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_yy_mm_of_birth` (lưu) | - | xb_partner_dob:19 | - |
| Permanent address same as contact address | `permanent_same_as_contact` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_partner_extend:9 | - |
| Permanent Country | `permanent_country_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.ref('base.vn', raise_if_not_found=False) | - | res.country | xb_partner_extend:16 | - |
| Permanent Province | `permanent_state_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.state | xb_partner_extend:20 | - |
| Permanent District | `permanent_district_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.district | xb_partner_extend:24 | - |
| Permanent Ward | `permanent_ward_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.ward | xb_partner_extend:28 | - |
| Permanent Street Name | `permanent_street_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.street | xb_partner_extend:32 | - |
| Permanent Street | `permanent_street` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_partner_extend:36 | - |
| Permanent Address | `permanent_address` | Text | Tùy chỉnh Xboss | - | - | - | compute `_compute_permanent_address` | - | xb_partner_extend:37 | - |
| Passport Number | `passport_number` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_partner_extend:44 | - |
| Bank / Lender | `is_bank` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_bank` (lưu) | - | xb_partner_extend:48 | xb_partner_type |
| Parent Company (Group) | `parent_company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_partner_extend:54 | - |
| Group Subsidiaries | `group_subsidiary_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_partner_extend:61 | - |
| Relationships | `relationship_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | res.partner.relationship | xb_partner_extend:64 | - |
| Contact Type | `partner_type_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_partner_type` (lưu) | res.partner.type | xb_partner_type:14 | - |
| - | `can_have_parent` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_get_partner_type_infos` | - | xb_partner_type:15 | - |
| All Partner Type | `multi_type_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_dummy_data` | res.partner.type | xb_partner_type:17 | - |
| Company types authorized for parent | `parent_type_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_dummy_data` | res.partner.type | xb_partner_type:18 | - |
| - | `parent_relation_label` | Char | Tùy chỉnh Xboss | - | True | - | related `partner_type_id.parent_relation_label` | - | xb_partner_type:20 | - |
| - | `display_child_partner` | Boolean | Tùy chỉnh Xboss | - | - | - | related `partner_type_id.display_child_partner` | - | xb_partner_type:21 | - |
| Child Commercial Partners | `child_partner_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_partner_type:22 | - |
| Short Code | `short_code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_partner_type:24 | - |
| - | `partner_type_code` | Selection | Tùy chỉnh Xboss | - | - | - | related `partner_type_id.code_generate` | - | xb_partner_type:25 | - |
| Field Required | `field_required` | Char | Tùy chỉnh Xboss | - | - | - | compute `_get_field_required` | - | xb_partner_type:26 | - |
| Parent Is Required | `parent_is_required` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_get_partner_type_infos` | - | xb_partner_type:27 | - |
| - | `unique_vat` | Boolean | Tùy chỉnh Xboss | - | - | - | related `partner_type_id.unique_vat` | - | xb_partner_type:28 | - |
| # Signatures | `signature_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_signature_count` | - | xb_sign:10 | - |
| - | `fiscal_country_codes` | Char | Chuẩn Odoo | - | - | - | compute `_compute_fiscal_country_codes` | - | account:340 | - |
| Total Receivable | `credit` | Monetary | Chuẩn Odoo | - | - | - | compute `_credit_debit_get` | - | account:538 | - |
| - | `credit_to_invoice` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_credit_to_invoice` | - | account:541 | - |
| Credit Limit | `credit_limit` | Float | Chuẩn Odoo | - | False | - | - | - | account:545 | - |
| Partner Limit | `use_partner_credit_limit` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_use_partner_credit_limit` | - | account:549 | - |
| - | `show_credit_limit` | Boolean | Chuẩn Odoo | - | - | lambda self: self.env.company.account_use_credit_limit | compute `_compute_show_credit_limit` | - | account:553 | - |
| Days Sales Outstanding (DSO) | `days_sales_outstanding` | Float | Chuẩn Odoo | - | - | - | compute `_compute_days_sales_outstanding` | - | account:556 | - |
| Total Payable | `debit` | Monetary | Chuẩn Odoo | - | - | - | compute `_credit_debit_get` | - | account:560 | - |
| Payable Limit | `debit_limit` | Monetary | Chuẩn Odoo | - | - | - | - | - | account:564 | - |
| Total Invoiced | `total_invoiced` | Monetary | Chuẩn Odoo | - | - | - | compute `_invoice_total` | - | account:565 | - |
| Currency | `currency_id` | Many2one | Chuẩn Odoo | - | True | - | compute `_get_company_currency` | res.currency | account:567 | - |
| Journal Items | `journal_item_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_journal_item_count` | - | account:569 | - |
| Account Payable | `property_account_payable_id` | Many2one | Chuẩn bị ghi đè | False | - | - | - | account.account | account:570 | xb_partner_account |
| Account Receivable | `property_account_receivable_id` | Many2one | Chuẩn bị ghi đè | False | - | - | - | account.account | account:575 | xb_partner_account |
| Fiscal Position | `property_account_position_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.fiscal.position | account:580 | - |
| Customer Payment Terms | `property_payment_term_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.payment.term | account:583 | - |
| Vendor Payment Terms | `property_supplier_payment_term_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.payment.term | account:586 | - |
| Companies that refers to partner | `ref_company_ids` | One2many | Chuẩn Odoo | - | - | - | - | res.company | account:589 | - |
| # Vendor Bills | `supplier_invoice_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_supplier_invoice_count` | - | account:591 | - |
| - | `has_unreconciled_entries` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_has_unreconciled_entries` | - | account:592 | - |
| Latest Invoices & Payments Matching Date | `last_time_entries_checked` | Datetime | Chuẩn Odoo | - | True | - | - | - | account:594 | - |
| Invoices | `invoice_ids` | One2many | Chuẩn Odoo | - | True | - | - | account.move | account:599 | - |
| Partner Contracts | `contract_ids` | One2many | Chuẩn Odoo | - | True | - | - | account.analytic.account | account:600 | - |
| Bank | `bank_account_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_bank_count` | - | account:601 | - |
| Degree of trust you have in this debtor | `trust` | Selection | Chuẩn Odoo | - | - | normal | - | `good` = Good Debtor; `normal` = Normal Debtor; `bad` = Bad Debtor | account:602 | - |
| Invoice | `invoice_warn` | Selection | Chuẩn Odoo | - | - | no-message | - | `WARNING_MESSAGE` | account:603 | - |
| Message for Invoice | `invoice_warn_msg` | Text | Chuẩn Odoo | - | - | - | - | - | account:604 | - |
| - | `supplier_rank` | Integer | Chuẩn Odoo | - | - | 0 | - | - | account:607 | - |
| - | `customer_rank` | Integer | Chuẩn Odoo | - | - | 0 | - | - | account:608 | - |
| - | `duplicated_bank_account_partners_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_duplicated_bank_account_partners_count` | - | account:611 | - |
| - | `is_coa_installed` | Boolean | Chuẩn Odoo | - | - | lambda partner: bool(partner.env.company.chart_template) | - | - | account:615 | - |
| Opportunities | `opportunity_ids` | One2many | Chuẩn Odoo | - | - | - | - | crm.lead | crm:18 | - |
| Opportunity | `opportunity_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_opportunity_count` | - | crm:19 | - |
| Projects | `project_ids` | One2many | Chuẩn Odoo | - | - | - | - | project.project | project:13 | - |
| Tasks | `task_ids` | One2many | Chuẩn Odoo | - | - | - | - | project.task | project:14 | - |
| # Tasks | `task_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_task_count` | - | project:15 | - |
| Customer Location | `property_stock_customer` | Many2one | Chuẩn Odoo | - | - | - | - | stock.location | stock:12 | - |
| Vendor Location | `property_stock_supplier` | Many2one | Chuẩn Odoo | - | - | - | - | stock.location | stock:16 | - |
| Stock Picking | `picking_warn` | Selection | Chuẩn Odoo | - | - | no-message | - | `WARNING_MESSAGE` | stock:20 | - |
| Message for Stock Picking | `picking_warn_msg` | Text | Chuẩn Odoo | - | - | - | - | - | stock:21 | - |
| Fuel Card No. | `fuel_card` | Char | Tùy chỉnh Xboss | - | - | - | - | - | vehicle_booking:8 | - |
| Visitors | `visitor_ids` | One2many | Chuẩn Odoo | - | - | - | - | website.visitor | website:12 | - |
| Tickets | `ticket_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | helpdesk.ticket | xb_helpdesk:8 | - |
| Tickets Count | `tickets_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_tickets_count` | - | xb_helpdesk:9 | - |
| My Sign Account | `mysign_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | mysign.user | xb_mysign:8 | - |
| Supplier Currency | `property_purchase_currency_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.currency | purchase:36 | - |
| Purchase Order Count | `purchase_order_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_purchase_order_count` | - | purchase:39 | - |
| Purchase Order Warning | `purchase_warn` | Selection | Chuẩn Odoo | - | - | no-message | - | `WARNING_MESSAGE` | purchase:40 | - |
| Message for Purchase Order | `purchase_warn_msg` | Text | Chuẩn Odoo | - | - | - | - | - | purchase:41 | - |
| Receipt Reminder | `receipt_reminder_email` | Boolean | Chuẩn Odoo | - | - | False | - | - | purchase:43 | - |
| Days Before Receipt | `reminder_date_before_receipt` | Integer | Chuẩn Odoo | - | - | 1 | - | - | purchase:45 | - |
| Buyer | `buyer_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.users | purchase:47 | - |
| Billing Type | `billing_type` | Selection | Tùy chỉnh Xboss | - | False | in_invoice | compute `_compute_billing_type` (lưu) | `in_invoice` = Vendor Bill; `in_receipt` = Purchase Receipt | xb_account_base:8 | - |
| Account Other Receivable | `property_account_other_receivable_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_account_base:15 | - |
| Account Other Payable | `property_account_other_payable_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_account_base:23 | - |
| Reminder Type | `property_followup_reminder_type` | Selection | Tùy chỉnh Xboss | - | - | automatic | - | `automatic` = Automatic; `manual` = Manual | xb_account_followup:13 | - |
| Next Reminder | `property_followup_next_reminder_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_followup:17 | - |
| Followup Journal Items | `followup_aml_ids` | One2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_followup_moves` | account.move.line | xb_account_followup:18 | - |
| - | `followup_move_ids` | One2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_followup_moves` | account.move | xb_account_followup:19 | - |
| # of Entries | `followup_move_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_followup_moves` | - | xb_account_followup:20 | - |
| Previous Follow-up Level | `followup_previous_level_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.followup.level | xb_account_followup:21 | - |
| Follow-up Level | `followup_level_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_followup_level_id` | account.followup.level | xb_account_followup:22 | - |
| Total Due | `folowup_total_due` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_folowup_total_due` | - | xb_account_followup:25 | - |
| Total Overdue | `folowup_total_overdue` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_folowup_total_due` | - | xb_account_followup:26 | - |
| Follow-up Status | `followup_status` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_followup_status` | `no_action_needed` = No Action Needed; `has_overdue` = Has Overdue; `in_need_of_action` = In need of action | xb_account_followup:27 | - |
| Has Access To Follow-up | `has_access_to_followup` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_has_access_to_followup` | - | xb_account_followup:32 | - |
| Applicants | `hr_applicant_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.applicant | xb_hr_recruitment:7 | - |
| Applicants Count | `hr_applicants_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_hr_applicants_count` | - | xb_hr_recruitment:10 | - |
| Domain Partner Type | `domain_partner_type` | Binary | Tùy chỉnh Xboss | - | - | - | compute `_compute_domain_partner_type` | - | xb_partner_account:9 | - |
| Project Issues | `issue_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_issue_count` | - | xb_project_issue:6 | - |
| Purchase Lines | `purchase_line_ids` | One2many | Chuẩn Odoo | - | - | - | - | purchase.order.line | purchase_stock:13 | - |
| On-Time Delivery Rate | `on_time_rate` | Float | Chuẩn Odoo | - | - | - | compute `_compute_on_time_rate` | - | purchase_stock:14 | - |
| Sale Order Count | `sale_order_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_sale_order_count` | - | sale:11 | - |
| Sales Order | `sale_order_ids` | One2many | Chuẩn Odoo | - | - | - | - | sale.order | sale:12 | - |
| Sales Warnings | `sale_warn` | Selection | Chuẩn Odoo | - | - | no-message | - | `WARNING_MESSAGE` | sale:13 | - |
| Message for Sales Order | `sale_warn_msg` | Text | Chuẩn Odoo | - | - | - | - | - | sale:14 | - |
| Construction IPC Count | `custom_construction_ipc_count` | Integer | Tùy chỉnh Xboss | - | True | 0 | compute `_compute_construction_ipc_count` | - | ipc_interim_payment_certificates_odoo:15 | - |
| # of Machine Repair | `request_count` | Integer | Tùy chỉnh Xboss | - | True | 0 | compute `_compute_request_count` | - | machine_repair_management:11 | - |
| Default Loan Journal | `property_loan_journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | xb_loan_management:7 | - |
| - | `state` | Selection | Tùy chỉnh Xboss | - | - | draft | - | `draft` = Draft; `approve` = Approved; `cancel` = Cancelled | odoo_contact_approval:32 | - |
| Approved By | `approver_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.users | odoo_contact_approval:36 | - |
| Tax ID Issue Date | `vat_issue_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reports:7 | - |
| Foreign Trade Partner | `property_foreign_trade_partner` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_property_foreign_trade_partner` | - | xb_foreign_trade:9 | - |
| Partner Level | `grade_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner.grade | xb_partner_patch_upgrade:9 | - |
| Product | `product_id_construction` | Many2one | Tùy chỉnh Xboss | - | - | - | - | product.product | construction_contracting_issue_tracking:8 | - |
| Price / Rate (Company Currency) | `price_rate` | Float | Tùy chỉnh Xboss | - | - | 0.0 | - | - | construction_contracting_issue_tracking:31 | - |
| - | `issue_ticket_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_ticket_count` (lưu) | - | construction_contracting_issue_tracking:38 | - |
| Construction Issue | `construction_ticket_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | construction.ticket | construction_contracting_issue_tracking:48 | - |
| Product | `rfi_product_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | product.product | project_request_for_information:8 | - |
| Price / Rate (Company Currency) | `rfi_price_rate` | Float | Tùy chỉnh Xboss | - | - | 0.0 | - | - | project_request_for_information:19 | - |
| - | `rfi_ticket_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_rfi_ticket_count` (lưu) | - | project_request_for_information:24 | - |
| Request for Informations | `rfi_request_information_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | request.information | project_request_for_information:28 | - |
| Default Serial | `l10n_vn_edi_serial_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.einvoice.serial | l10n_vn_xb_edi:7 | - |
| Customer get einvoice | `customer_get_einvoice` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | l10n_vn_xb_edi:15 | - |
| E-Invoice Replacement Email | `einvoice_replacement_email` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_einvoice_replacement_email` (lưu) | - | l10n_vn_xb_edi:18 | hotfix_sinvoice_4 |
| S-Invoice Budget Relationship Unit Code | `sinvoice_budget_relationship_unit_code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | l10n_vn_xb_accounting_sinvoice:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | base |
| `active` | create_override | - | xb_users |
| `active_lang_count` | compute | ['lang'] | base |
| `bank_account_count` | compute | - | account |
| `billing_type` | field_default | in_invoice | xb_account_base |
| `billing_type` | compute | ['is_company', 'commercial_partner_id.is_company'] | xb_account_base |
| `calendar_last_notif_ack` | field_default | fields.Datetime.now | calendar |
| `can_have_parent` | compute | ['partner_type_id'] | xb_partner_type |
| `category_id` | field_default | _default_category | base |
| `certifications_company_count` | compute | ['is_company', 'child_ids.certifications_count'] | survey |
| `certifications_count` | compute | ['is_company'] | survey |
| `color` | field_default | - | base |
| `commercial_company_name` | compute | ['company_name', 'parent_id.is_company', 'commercial_partner_id.name'] | base |
| `commercial_partner_id` | compute | ['is_company', 'parent_id.commercial_partner_id'] | base |
| `commercial_transactions_ok` | compute | ['company_type', 'parent_id', 'parent_id.company_type'] | xb_partner |
| `company_id` | default_get | - | base |
| `company_id` | onchange | ['parent_id', 'company_id'] | base _onchange_company_id |
| `company_name` | create_override | - | base |
| `company_registry` | compute | - | base |
| `company_type` | field_default | - | hotfix_cc1_hcm_4 |
| `company_type` | create_override | - | xb_partner |
| `company_type` | compute | ['is_company'] | hotfix_cc1_hcm_4 |
| `complete_name` | compute | ['is_company', 'name', 'parent_id.name', 'type', 'company_name', 'commercial_company_name', 'name', 'company_type', 'vat', 'parent_id', 'parent_id.name', 'company_name', 'represent', 'type'] | xb_partner |
| `contact_address` | compute | ['lambda self: self._display_address_depends()'] | base |
| `contact_address_html` | compute | ['lambda self: self._display_address_depends()'] | xb_partner |
| `contact_address_inline` | compute | ['contact_address'] | mail |
| `country_code` | related | country_id.code | - |
| `country_id` | field_default | _get_default_country | xb_partner |
| `country_id` | onchange | ['state_id'] | base _onchange_state |
| `credit` | compute | ['company'] | account |
| `credit_to_invoice` | compute | ['company'] | sale |
| `currency_id` | compute | - | account |
| `custom_construction_ipc_count` | field_default | - | ipc_interim_payment_certificates_odoo |
| `custom_construction_ipc_count` | compute | - | ipc_interim_payment_certificates_odoo |
| `customer` | action_context | 0 | odoo_job_costing_management action_partner_contractor_form |
| `customer` | action_context | 0 | job_order_subcontracting action_subcontractor_vendor |
| `customer_get_einvoice` | field_default | True | l10n_vn_xb_edi |
| `customer_rank` | field_default | - | account |
| `customer_rank` | create_override | - | account |
| `customer_rank` | create_override | - | xb_partner_account |
| `customer_rank` | action_context | 1 | account res_partner_action_customer |
| `days_sales_outstanding` | compute | ['credit'] | account |
| `debit` | compute | ['company'] | account |
| `default_image_path` | compute | ['image_1920', 'type', 'company_type'] | xb_partner |
| `default_parent_image_path` | related | parent_id.default_image_path | - |
| `display_address` | related | country_id.display_address | - |
| `display_child_partner` | related | partner_type_id.display_child_partner | - |
| `domain_partner_type` | compute | ['company_type', 'is_company', 'res_partner_search_mode'] | xb_partner_account |
| `duplicated_bank_account_partners_count` | compute | ['bank_ids'] | account |
| `dyob` | compute | ['birthday'] | xb_partner_dob |
| `einvoice_replacement_email` | compute | ['email', 'email'] | hotfix_sinvoice_4 |
| `email` | button_context | email | mail mail_action_blacklist_remove |
| `email_formatted` | compute | ['name', 'email'] | base |
| `employees_count` | compute | - | hr |
| `field_required` | compute | ['partner_type_id', 'parent_id'] | xb_partner_type |
| `fiscal_country_codes` | compute | ['company_id', 'allowed_company_ids'] | account |
| `followup_aml_ids` | compute | - | xb_account_followup |
| `followup_level_id` | compute | ['followup_previous_level_id', 'folowup_total_overdue'] | xb_account_followup |
| `followup_move_count` | compute | - | xb_account_followup |
| `followup_move_ids` | compute | - | xb_account_followup |
| `followup_status` | compute | - | xb_account_followup |
| `folowup_total_due` | compute | - | xb_account_followup |
| `folowup_total_overdue` | compute | - | xb_account_followup |
| `has_access_to_followup` | compute | ['followup_status'] | xb_account_followup |
| `has_unreconciled_entries` | compute | - | account |
| `hr_applicants_count` | compute | - | xb_hr_recruitment |
| `im_status` | compute | - | hr_holidays |
| `invoice_warn` | field_default | no-message | account |
| `is_bank` | compute | ['partner_type_id'] | xb_partner_type |
| `is_coa_installed` | field_default | lambda partner: bool(partner.env.company.chart_template) | account |
| `is_company` | field_default | - | xb_partner |
| `is_company` | create_override | - | xb_partner |
| `is_company` | action_context | True | base action_partner_customer_form |
| `is_company` | action_context | True | base action_partner_supplier_form |
| `is_company` | action_context | True | contacts action_contacts |
| `is_company` | action_context | True | account res_partner_action_customer |
| `is_company` | action_context | True | account res_partner_action_supplier |
| `is_company` | onchange | ['company_type'] | base onchange_company_type |
| `is_employee_relative` | compute | ['employee_relative_ids'] | xb_hr_employee_relative |
| `is_public` | compute | - | base |
| `issue_count` | compute | - | xb_project_issue |
| `issue_ticket_count` | compute | ['construction_ticket_ids'] | construction_contracting_issue_tracking |
| `journal_item_count` | compute | - | account |
| `lang` | default_get | - | base |
| `lang` | default_get | - | xb_partner |
| `lang` | onchange | ['parent_id'] | base _onchange_parent_id_for_lang |
| `mapping_address` | compute | ['street', 'street2', 'zip', 'city', 'country_id'] | xb_web_map |
| `meeting_count` | compute | - | calendar |
| `mob` | compute | ['birthday'] | xb_partner_dob |
| `mobile` | onchange | ['mobile', 'country_id', 'company_id'] | phone_validation _onchange_mobile_validation |
| `multi_type_ids` | compute | - | xb_partner_type |
| `name` | onchange | ['vat'] | advanced_company_tax_vietnam get_company_info_from_vat |
| `not_display_address` | related | country_id.not_display_address | - |
| `on_time_rate` | compute | ['purchase_line_ids'] | purchase_stock |
| `opportunity_count` | compute | - | crm |
| `parent_is_required` | compute | ['partner_type_id'] | xb_partner_type |
| `parent_name` | related | parent_id.name | - |
| `parent_relation_label` | related | partner_type_id.parent_relation_label | - |
| `parent_type_ids` | compute | - | xb_partner_type |
| `partner_id` | button_context | id | account action_view_partner_invoices |
| `partner_id` | button_context | id | crm action_view_opportunity |
| `partner_id` | button_context | id | project %(project_task_action_from_partner)d |
| `partner_id` | button_context | active_id | xb_project_issue %(action_view_issues)d |
| `partner_id` | button_context | id | xb_account_reports open_partner_ledger |
| `partner_id` | button_context | active_id | construction_contracting_issue_tracking show_ticket |
| `partner_id` | button_context | active_id | project_request_for_information action_rfi_show_ticket |
| `partner_share` | compute | ['user_ids.share', 'user_ids.active', 'user_ids.share', 'user_ids.active'] | xb_partner |
| `partner_type_code` | related | partner_type_id.code_generate | - |
| `partner_type_id` | compute | ['company_type', 'type'] | xb_partner_type |
| `payment_token_count` | compute | ['payment_token_ids'] | payment |
| `permanent_address` | compute | ['permanent_same_as_contact', 'permanent_street', 'permanent_street_id', 'permanent_ward_id', 'permanent_district_id', 'permanent_state_id', 'permanent_country_id', 'street', 'street_id', 'ward_id', ' | xb_partner_extend |
| `permanent_country_id` | field_default | lambda self: self.env.ref('base.vn', raise_if_not_found=False) | xb_partner_extend |
| `permanent_country_id` | default_get | - | xb_partner_extend |
| `permanent_country_id` | create_override | - | xb_partner_extend |
| `permanent_district_id` | create_override | - | xb_partner_extend |
| `permanent_district_id` | onchange | ['permanent_country_id'] | xb_partner_extend _onchange_permanent_country_id |
| `permanent_district_id` | onchange | ['permanent_state_id'] | xb_partner_extend _onchange_permanent_state_id |
| `permanent_same_as_contact` | field_default | True | xb_partner_extend |
| `permanent_state_id` | create_override | - | xb_partner_extend |
| `permanent_state_id` | onchange | ['permanent_country_id'] | xb_partner_extend _onchange_permanent_country_id |
| `permanent_street` | create_override | - | xb_partner_extend |
| `permanent_street_id` | create_override | - | xb_partner_extend |
| `permanent_street_id` | onchange | ['permanent_country_id'] | xb_partner_extend _onchange_permanent_country_id |
| `permanent_street_id` | onchange | ['permanent_state_id'] | xb_partner_extend _onchange_permanent_state_id |
| `permanent_street_id` | onchange | ['permanent_district_id'] | xb_partner_extend _onchange_permanent_district_id |
| `permanent_ward_id` | create_override | - | xb_partner_extend |
| `permanent_ward_id` | onchange | ['permanent_country_id'] | xb_partner_extend _onchange_permanent_country_id |
| `permanent_ward_id` | onchange | ['permanent_state_id'] | xb_partner_extend _onchange_permanent_state_id |
| `permanent_ward_id` | onchange | ['permanent_district_id'] | xb_partner_extend _onchange_permanent_district_id |
| `phone` | button_context | phone | sms phone_action_blacklist_remove |
| `phone` | button_context | mobile | sms phone_action_blacklist_remove |
| `phone` | onchange | ['phone', 'country_id', 'company_id'] | phone_validation _onchange_phone_validation |
| `phone` | onchange | ['vat'] | advanced_company_tax_vietnam get_company_info_from_vat |
| `phone_display` | compute | - | xb_partner |
| `picking_warn` | field_default | no-message | stock |
| `plan_to_change_bike` | field_default | - | fleet |
| `plan_to_change_car` | field_default | - | fleet |
| `price_rate` | field_default | - | construction_contracting_issue_tracking |
| `property_followup_reminder_type` | field_default | automatic | xb_account_followup |
| `property_foreign_trade_partner` | compute | ['country_id', 'company', 'allowed_company_ids'] | xb_foreign_trade |
| `property_product_pricelist` | compute | ['country_id', 'company', 'country_code'] | product |
| `property_stock_customer` | onchange | ['property_foreign_trade_partner', 'country_id'] | xb_foreign_trade _inverse_property_foreign_trade_partner |
| `purchase_order_count` | compute | - | purchase |
| `purchase_warn` | field_default | no-message | purchase |
| `receipt_reminder_email` | field_default | - | purchase |
| `ref` | create_override | - | xb_partner_type |
| `relative_employee_ids` | compute | ['employee_relative_ids.employee_id'] | xb_hr_employee_relative |
| `reminder_date_before_receipt` | field_default | 1 | purchase |
| `request_count` | field_default | - | machine_repair_management |
| `request_count` | compute | - | machine_repair_management |
| `rfi_price_rate` | field_default | - | project_request_for_information |
| `rfi_ticket_count` | compute | ['rfi_request_information_ids'] | project_request_for_information |
| `sale_order_count` | compute | - | sale |
| `sale_warn` | field_default | no-message | sale |
| `same_company_registry_partner_id` | compute | ['vat', 'company_id', 'company_registry'] | base |
| `same_vat_partner_id` | compute | ['vat', 'company_id', 'company_registry'] | base |
| `sanitized_mobile` | compute | ['mobile', 'country_id'] | xb_partner |
| `sanitized_phone` | compute | ['phone', 'country_id'] | xb_partner |
| `self` | compute | - | base |
| `show_credit_limit` | field_default | lambda self: self.env.company.account_use_credit_limit | account |
| `show_credit_limit` | compute | ['company'] | account |
| `signature_count` | compute | - | xb_sign |
| `signup_token` | compute | - | auth_signup |
| `signup_url` | compute | - | auth_signup |
| `signup_valid` | compute | ['signup_token', 'signup_expiration'] | auth_signup |
| `state` | field_default | draft | odoo_contact_approval |
| `state_id` | onchange | ['country_id'] | base _onchange_country_id |
| `street` | onchange | ['vat'] | advanced_company_tax_vietnam get_company_info_from_vat |
| `supplier` | action_context | 1 | odoo_job_costing_management action_partner_contractor_form |
| `supplier` | action_context | 1 | job_order_subcontracting action_subcontractor_vendor |
| `supplier_invoice_count` | compute | - | account |
| `supplier_rank` | field_default | - | account |
| `supplier_rank` | create_override | - | account |
| `supplier_rank` | create_override | - | xb_partner_account |
| `supplier_rank` | action_context | 1 | account res_partner_action_supplier |
| `task_count` | compute | - | project |
| `team_id` | compute | ['parent_id'] | crm |
| `tickets_count` | compute | - | xb_helpdesk |
| `total_invoiced` | compute | - | account |
| `trust` | field_default | normal | account |
| `type` | field_default | contact | base |
| `type` | default_get | - | base |
| `type` | create_override | - | xb_partner |
| `type` | button_context | 'opportunity' | crm action_view_opportunity |
| `tz` | field_default | lambda self: self._context.get('tz') | base |
| `tz_offset` | compute | ['tz'] | base |
| `unique_vat` | related | partner_type_id.unique_vat | - |
| `use_partner_credit_limit` | compute | ['company'] | account |
| `user_id` | compute | ['parent_id'] | base |
| `website` | create_override | - | base |
| `yob` | compute | ['birthday'] | xb_partner_dob |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `onchange_parent_id` | parent_id | - | base/models/res_partner.py:472 |
| `_onchange_parent_id_for_lang` | parent_id | lang | base/models/res_partner.py:497 |
| `_onchange_country_id` | country_id | state_id | base/models/res_partner.py:504 |
| `_onchange_state` | state_id | country_id | base/models/res_partner.py:509 |
| `onchange_email` | email | - | base/models/res_partner.py:514 |
| `_onchange_company_id` | parent_id, company_id | company_id | base/models/res_partner.py:519 |
| `onchange_company_type` | company_type | is_company | base/models/res_partner.py:566 |
| `_onchange_phone_validation` | phone, country_id, company_id | phone | phone_validation/models/res_partner.py:12 |
| `_onchange_mobile_validation` | mobile, country_id, company_id | mobile | phone_validation/models/res_partner.py:17 |
| `get_company_info_from_vat` | vat | name, phone, street | advanced_company_tax_vietnam/models/res_partner.py:20 |
| `_onchange_sync_permanent` | permanent_same_as_contact, country_id, state_id, district_id, ward_id, street_id, street | - | xb_partner_extend/models/res_partner.py:159 |
| `_onchange_permanent_country_id` | permanent_country_id | permanent_district_id, permanent_state_id, permanent_street_id, permanent_ward_id | xb_partner_extend/models/res_partner.py:165 |
| `_onchange_permanent_state_id` | permanent_state_id | permanent_district_id, permanent_street_id, permanent_ward_id | xb_partner_extend/models/res_partner.py:175 |
| `_onchange_permanent_district_id` | permanent_district_id | permanent_street_id, permanent_ward_id | xb_partner_extend/models/res_partner.py:184 |
| `_onchange_partner_type` | partner_type_id, parent_id | - | xb_partner_type/models/res_partner.py:131 |
| `_inverse_property_foreign_trade_partner` | property_foreign_trade_partner, country_id | property_stock_customer | xb_foreign_trade/models/res_partner.py:30 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `complete_name` | `_compute_complete_name` | Có | is_company, name, parent_id.name, type, company_name, commercial_company_name, name, company_type, vat, parent_id, parent_id.name, company_name, represent, type | xb_partner/models/res_partner.py:446 |
| `active_lang_count` | `_compute_active_lang_count` | Không | lang | base/models/res_partner.py:371 |
| `tz_offset` | `_compute_tz_offset` | Không | tz | base/models/res_partner.py:377 |
| `user_id` | `_compute_user_id` | Có | parent_id | base/models/res_partner.py:382 |
| `same_vat_partner_id` | `_compute_same_vat_partner_id` | Không | vat, company_id, company_registry | base/models/res_partner.py:396 |
| `same_company_registry_partner_id` | `_compute_same_vat_partner_id` | Không | vat, company_id, company_registry | base/models/res_partner.py:396 |
| `company_registry` | `_compute_company_registry` | Có | - | base/models/res_partner.py:445 |
| `email_formatted` | `_compute_email_formatted` | Không | name, email | base/models/res_partner.py:524 |
| `is_public` | `_compute_is_public` | Không | - | base/models/res_partner.py:715 |
| `company_type` | `_compute_company_type` | Có | is_company | hotfix_cc1_hcm_4/models/res_partner.py:18 |
| `partner_share` | `_compute_partner_share` | Có | user_ids.share, user_ids.active, user_ids.share, user_ids.active | xb_partner/models/res_partner.py:491 |
| `contact_address` | `_compute_contact_address` | Có | lambda self: self._display_address_depends() | base/models/res_partner.py:423 |
| `commercial_partner_id` | `_compute_commercial_partner` | Có | is_company, parent_id.commercial_partner_id | base/models/res_partner.py:432 |
| `commercial_company_name` | `_compute_commercial_company_name` | Có | company_name, parent_id.is_company, commercial_partner_id.name | base/models/res_partner.py:440 |
| `self` | `_compute_get_ids` | Không | - | base/models/res_partner.py:427 |
| `im_status` | `_compute_im_status` | Không | - | hr_holidays/models/res_partner.py:11 |
| `contact_address_inline` | `_compute_contact_address_inline` | Không | contact_address | mail/models/res_partner.py:31 |
| `signup_token` | `_compute_token` | Không | - | auth_signup/models/res_partner.py:55 |
| `signup_valid` | `_compute_signup_valid` | Không | signup_token, signup_expiration | auth_signup/models/res_partner.py:39 |
| `signup_url` | `_compute_signup_url` | Không | - | auth_signup/models/res_partner.py:45 |
| `meeting_count` | `_compute_meeting_count` | Không | - | calendar/models/res_partner.py:19 |
| `property_product_pricelist` | `_compute_product_pricelist` | Không | country_id, company, country_code | product/models/res_partner.py:22 |
| `team_id` | `_compute_team_id` | Có | parent_id | crm/models/res_partner.py:44 |
| `mapping_address` | `_compute_mapping_address` | Không | street, street2, zip, city, country_id | xb_web_map/models/res_partner.py:58 |
| `employees_count` | `_compute_employees_count` | Không | - | hr/models/res_partner.py:15 |
| `certifications_count` | `_compute_certifications_count` | Không | is_company | survey/models/res_partner.py:14 |
| `certifications_company_count` | `_compute_certifications_company_count` | Không | is_company, child_ids.certifications_count | survey/models/res_partner.py:24 |
| `commercial_transactions_ok` | `_compute_commercial_transactions` | Có | company_type, parent_id, parent_id.company_type | xb_partner/models/res_partner.py:381 |
| `sanitized_phone` | `_compute_sanitized_phone` | Có | phone, country_id | xb_partner/models/res_partner.py:430 |
| `sanitized_mobile` | `_compute_sanitized_mobile` | Có | mobile, country_id | xb_partner/models/res_partner.py:435 |
| `contact_address_html` | `_compute_no_store_contact_address` | Không | lambda self: self._display_address_depends() | xb_partner/models/res_partner.py:161 |
| `phone_display` | `_compute_phone_display` | Không | - | xb_partner/models/res_partner.py:172 |
| `default_image_path` | `_compute_default_image_path` | Có | image_1920, type, company_type | xb_partner/models/res_partner.py:144 |
| `payment_token_count` | `_compute_payment_token_count` | Không | payment_token_ids | payment/models/res_partner.py:15 |
| `relative_employee_ids` | `_compute_relative_employee_ids` | Có | employee_relative_ids.employee_id | xb_hr_employee_relative/models/res_partner.py:15 |
| `is_employee_relative` | `_compute_is_employee_relative` | Có | employee_relative_ids | xb_hr_employee_relative/models/res_partner.py:20 |
| `dyob` | `_compute_yy_mm_of_birth` | Có | birthday | xb_partner_dob/models/res_partner.py:25 |
| `mob` | `_compute_yy_mm_of_birth` | Có | birthday | xb_partner_dob/models/res_partner.py:25 |
| `yob` | `_compute_yy_mm_of_birth` | Có | birthday | xb_partner_dob/models/res_partner.py:25 |
| `permanent_address` | `_compute_permanent_address` | Không | permanent_same_as_contact, permanent_street, permanent_street_id, permanent_ward_id, permanent_district_id, permanent_state_id, permanent_country_id, street, street_id, ward_id, district_id, state_id, | xb_partner_extend/models/res_partner.py:88 |
| `is_bank` | `_compute_is_bank` | Có | partner_type_id | xb_partner_type/models/res_partner.py:37 |
| `partner_type_id` | `_compute_partner_type` | Có | company_type, type | xb_partner_type/models/res_partner.py:146 |
| `can_have_parent` | `_get_partner_type_infos` | Không | partner_type_id | xb_partner_type/models/res_partner.py:81 |
| `multi_type_ids` | `_compute_dummy_data` | Không | - | xb_partner_type/models/res_partner.py:52 |
| `parent_type_ids` | `_compute_dummy_data` | Không | - | xb_partner_type/models/res_partner.py:52 |
| `field_required` | `_get_field_required` | Không | partner_type_id, parent_id | xb_partner_type/models/res_partner.py:58 |
| `parent_is_required` | `_get_partner_type_infos` | Không | partner_type_id | xb_partner_type/models/res_partner.py:81 |
| `signature_count` | `_compute_signature_count` | Không | - | xb_sign/models/res_partner.py:12 |
| `fiscal_country_codes` | `_compute_fiscal_country_codes` | Không | company_id, allowed_company_ids | account/models/partner.py:344 |
| `credit` | `_credit_debit_get` | Không | company | account/models/partner.py:359 |
| `credit_to_invoice` | `_compute_credit_to_invoice` | Không | company | sale/models/res_partner.py:73 |
| `use_partner_credit_limit` | `_compute_use_partner_credit_limit` | Không | company | account/models/partner.py:662 |
| `show_credit_limit` | `_compute_show_credit_limit` | Không | company | account/models/partner.py:673 |
| `days_sales_outstanding` | `_compute_days_sales_outstanding` | Không | credit | account/models/partner.py:465 |
| `debit` | `_credit_debit_get` | Không | company | account/models/partner.py:359 |
| `total_invoiced` | `_invoice_total` | Không | - | account/models/partner.py:443 |
| `currency_id` | `_get_company_currency` | Không | - | account/models/partner.py:530 |
| `journal_item_count` | `_compute_journal_item_count` | Không | - | account/models/partner.py:484 |
| `supplier_invoice_count` | `_compute_supplier_invoice_count` | Không | - | account/models/partner.py:623 |
| `has_unreconciled_entries` | `_compute_has_unreconciled_entries` | Không | - | account/models/partner.py:489 |
| `bank_account_count` | `_compute_bank_count` | Không | - | account/models/partner.py:617 |
| `duplicated_bank_account_partners_count` | `_compute_duplicated_bank_account_partners_count` | Không | bank_ids | account/models/partner.py:657 |
| `opportunity_count` | `_compute_opportunity_count` | Không | - | crm/models/res_partner.py:48 |
| `task_count` | `_compute_task_count` | Không | - | project/models/res_partner.py:29 |
| `tickets_count` | `_compute_tickets_count` | Không | - | xb_helpdesk/models/res_partner.py:11 |
| `purchase_order_count` | `_compute_purchase_order_count` | Không | - | purchase/models/res_partner.py:13 |
| `billing_type` | `_compute_billing_type` | Có | is_company, commercial_partner_id.is_company | xb_account_base/models/res_partner.py:47 |
| `followup_aml_ids` | `_compute_followup_moves` | Không | - | xb_account_followup/models/res_partner.py:68 |
| `followup_move_ids` | `_compute_followup_moves` | Không | - | xb_account_followup/models/res_partner.py:68 |
| `followup_move_count` | `_compute_followup_moves` | Không | - | xb_account_followup/models/res_partner.py:68 |
| `followup_level_id` | `_compute_followup_level_id` | Không | followup_previous_level_id, folowup_total_overdue | xb_account_followup/models/res_partner.py:132 |
| `folowup_total_due` | `_compute_folowup_total_due` | Không | - | xb_account_followup/models/res_partner.py:83 |
| `folowup_total_overdue` | `_compute_folowup_total_due` | Không | - | xb_account_followup/models/res_partner.py:83 |
| `followup_status` | `_compute_followup_status` | Không | - | xb_account_followup/models/res_partner.py:149 |
| `has_access_to_followup` | `_compute_has_access_to_followup` | Không | followup_status | xb_account_followup/models/res_partner.py:40 |
| `hr_applicants_count` | `_compute_hr_applicants_count` | Không | - | xb_hr_recruitment/models/res_partner.py:13 |
| `domain_partner_type` | `_compute_domain_partner_type` | Không | company_type, is_company, res_partner_search_mode | xb_partner_account/models/res_partner.py:76 |
| `issue_count` | `_compute_issue_count` | Không | - | xb_project_issue/models/res_partner.py:8 |
| `on_time_rate` | `_compute_on_time_rate` | Không | purchase_line_ids | purchase_stock/models/res_partner.py:20 |
| `sale_order_count` | `_compute_sale_order_count` | Không | - | sale/models/res_partner.py:20 |
| `custom_construction_ipc_count` | `_compute_construction_ipc_count` | Không | - | ipc_interim_payment_certificates_odoo/models/res_partner.py:10 |
| `request_count` | `_compute_request_count` | Không | - | machine_repair_management/models/res_partner.py:19 |
| `property_foreign_trade_partner` | `_compute_property_foreign_trade_partner` | Không | country_id, company, allowed_company_ids | xb_foreign_trade/models/res_partner.py:25 |
| `issue_ticket_count` | `_ticket_count` | Có | construction_ticket_ids | construction_contracting_issue_tracking/models/res_partner.py:20 |
| `rfi_ticket_count` | `_compute_rfi_ticket_count` | Có | rfi_request_information_ids | project_request_for_information/models/res_partner.py:15 |
| `einvoice_replacement_email` | `_compute_einvoice_replacement_email` | Có | email, email | hotfix_sinvoice_4/models/res_partner.py:12 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_parent_id` | parent_id | You cannot create recursive Partner hierarchies. | base/models/res_partner.py:460 |
| `_check_barcode_unicity` | barcode | Another partner already has this barcode | base/models/res_partner.py:570 |
| `_unlink_except_user` | - | -; You cannot delete contacts linked to an active user. Ask an administrator to archive their associated user first.  Linked active users : %(names)s | base/models/res_partner.py:803 |
| `_check_ref` | ref | Internal Reference must be unique! | xb_partner/models/res_partner.py:189 |
| `_check_citizen_date` | citizen_issue_date, citizen_expiry_date | Citizen Card's Issue Date must be before Citizen Card's Expiry Date! | xb_partner/models/res_partner.py:200 |
| `_unlink_except_group_hr_user` | - | Only users having HR Officer access rights will be able to delete the employee's relatives | xb_hr_employee_relative/models/res_partner.py:25 |
| `_check_vat_unique` | vat, active | A partner with the same Vat ID already exists: %s. Please check again | xb_partner_type/models/res_partner.py:45 |
| `_unlink_if_partner_in_account_move` | - | The partner cannot be deleted because it is used in Accounting | account/models/partner.py:762 |
| `_ensure_same_company_than_projects` | company_id, project_ids | Partner company cannot be different from its assigned projects' company | project/models/res_partner.py:18 |
| `_ensure_same_company_than_tasks` | company_id, task_ids | Partner company cannot be different from its assigned tasks' company | project/models/res_partner.py:24 |
| `_check_mysign_id_unique` | mysign_id | This MySign account is already linked to another partner: %s | xb_mysign/models/res_partner.py:11 |
| `_unlink_if_partner_in_purchase_order` | - | The partner cannot be deleted because it is used as a dropship address | purchase/models/res_partner.py:50 |
| SQL `check_name` | CHECK( (type='contact' AND name IS NOT NULL) or (type!='contact') ) | Contacts require a name | base/models/res_partner.py:177 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Create company | `create_company` | object | is_company or company_name == '' or not company_name | - | - | base |
| Compute based on address | `geo_localize` | object | partner_latitude != 0 or partner_longitude != 0 | - | - | base_geolocalize |
| Refresh | `geo_localize` | object | partner_latitude == 0 and partner_longitude == 0 | - | - | base_geolocalize |
| - | `mail_action_blacklist_remove` | object | not is_blacklisted | base.group_user | - | mail |
| - | `schedule_meeting` | object | - | - | - | calendar |
| the parent company | `open_commercial_entity` | object | - | - | - | product |
| - | `action_open_employees` | object | employees_count == 0 | hr.group_hr_user | - | hr |
| - | `phone_action_blacklist_remove` | object | not phone_blacklisted | base.group_user | - | sms |
| - | `phone_action_blacklist_remove` | object | not mobile_blacklisted | base.group_user | - | sms |
| - | `action_view_certifications` | object | certifications_count == 0 or is_company | survey.group_survey_user | - | survey |
| - | `action_view_certifications` | object | certifications_company_count == 0 or not is_company | survey.group_survey_user | - | survey |
| the parent company | `open_commercial_entity` | object | - | - | - | xb_partner |
| - | `%(payment.action_payment_token)d` | action | payment_token_count == 0 | - | - | payment |
| - | `open_signatures` | object | signature_count == 0 or is_company | xb_sign.group_sign_user | - | xb_sign |
| - | `action_view_partner_invoices` | object | - | account.group_account_invoice,account.group_account_readonly | - | account |
| - | `%(account.res_partner_action_supplier_bills)d` | action | supplier_invoice_count == 0 | account.group_account_invoice | - | account |
| Partners | `action_view_partner_with_same_bank` | object | - | - | - | account |
| the parent company | `open_commercial_entity` | object | - | - | - | account |
| - | `action_view_opportunity` | object | - | sales_team.group_sale_salesman | - | crm |
| - | `%(project_task_action_from_partner)d` | action | task_count == 0 | project.group_project_user | - | project |
| - | `action_view_tickets` | object | - | - | - | xb_helpdesk |
| - | `%(purchase.act_res_partner_2_purchase_order)d` | action | - | purchase.group_purchase_user | - | purchase |
| Follow up | `action_open_followup` | object | - | - | - | xb_account_followup |
| - | `get_formview_action` | object | - | - | - | xb_account_followup |
| - | `action_view_moves` | object | - | account.group_account_user | - | xb_account_followup |
| - | `action_view_applicants` | object | hr_applicants_count == 0 | hr_recruitment.group_hr_recruitment_user | - | xb_hr_recruitment |
| - | `%(action_view_issues)d` | action | - | project.group_project_user | - | xb_project_issue |
| - | `%(action_purchase_vendor_delay_report)d` | action | - | purchase.group_purchase_user | - | purchase_stock |
| - | `action_view_sale_order` | object | - | sales_team.group_sale_salesman | - | sale |
| - | `%(payment.action_payment_token)d` | - | - | - | - | sale |
| - | `show_construction_ipc_contractor` | object | - | project.group_project_user,account.group_account_invoice | - | ipc_interim_payment_certificates_odoo |
| - | `open_repair_request` | object | request_count == 0 | - | - | machine_repair_management |
| Change order | `show_changeorder` | object | - | - | - | construction_contracting_change_order |
| Approve | `action_approve_contact` | object | state != 'draft' | odoo_contact_approval.group_contacts_approval | - | odoo_contact_approval |
| Cancel | `action_cancel_contact` | object | state != 'draft' | odoo_contact_approval.group_contacts_approval | - | odoo_contact_approval |
| Reset | `action_reset_contact` | object | state  not in ['approve', 'cancel'] | odoo_contact_approval.group_contacts_approval | - | odoo_contact_approval |
| - | `open_partner_ledger` | object | - | account.group_account_invoice | - | xb_account_reports |
| - | `show_ticket` | object | - | - | - | construction_contracting_issue_tracking |
| - | `action_rfi_show_ticket` | object | 1 | - | - | project_request_for_information |
| Requests Information | `action_view_rfi_request` | object | - | - | - | project_request_for_information |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:781 | Có | 2/3 | company_name, website | tạo ? | - | - | - | gọi _check_import_consistency,_clean_website |
| 2 | xb_users | Tùy chỉnh Xboss | models/res_partner.py:8 | Có | 1/0 | active | tạo ? | - | - | - | ghi đè chuẩn |
| 3 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:212 | Có | 1/0 | company_type, is_company, type | tạo ? | - | - | - | ghi đè chuẩn |
| 4 | xb_partner_extend | Tùy chỉnh Xboss | models/res_partner.py:115 | Có | 1/0 | permanent_country_id, permanent_district_id, permanent_state_id, permanent_street, permanent_street_id, permanent_ward_id | tạo ? | - | - | - | ghi đè chuẩn |
| 5 | xb_partner_type | Tùy chỉnh Xboss | models/res_partner.py:182 | Có | 2/0 | ref | tạo ? | - | - | - | ghi đè chuẩn; gọi _get_inherit_values |
| 6 | account | Chuẩn Odoo | models/partner.py:749 | Có | 4/0 | customer_rank, supplier_rank | tạo ? | - | - | - | - |
| 7 | xb_partner_account | Tùy chỉnh Xboss | models/res_partner.py:12 | Có | 2/0 | customer_rank, supplier_rank | tạo ? | - | - | - | ghi đè chuẩn |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:720 | Có | 6/3 | company_id, company_name, is_company, website | - | - | 4 | -; You cannot archive contacts linked to an active user. Ask an administrator to archive their associated user first.  Linked active users : %(names)s; The selected company is not compatible with the  | gọi _clean_website |
| 2 | xb_users | Tùy chỉnh Xboss | models/res_partner.py:14 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |
| 3 | base_geolocalize | Chuẩn Odoo | models/res_partner.py:13 | Có | 1/0 | partner_latitude, partner_longitude | - | - | - | - | - |
| 4 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:388 | Có | 1/1 | subsidiaries_affiliated_ids | - | - | - | - | ghi đè chuẩn |
| 5 | xb_partner_extend | Tùy chỉnh Xboss | models/res_partner.py:126 | Có | 1/3 | permanent_country_id, permanent_district_id, permanent_state_id, permanent_street, permanent_street_id, permanent_ward_id | - | - | - | - | ghi đè chuẩn |
| 6 | xb_partner_type | Tùy chỉnh Xboss | models/res_partner.py:205 | Có | 2/2 | - | - | - | - | - | ghi đè chuẩn; gọi _generate_code,_get_inherit_values |
| 7 | xb_sign | Tùy chỉnh Xboss | models/res_partner.py:34 | Có | 1/2 | - | tạo sign.log | - | 2 | - | ghi đè chuẩn; message_post |

### `_commercial_fields`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:606 | Không | - | - | - | - | - | - | - |
| 2 | product | Chuẩn Odoo | models/res_partner.py:48 | Có | 0/0 | - | - | - | - | - | - |
| 3 | account | Chuẩn Odoo | models/partner.py:682 | Có | 0/0 | - | - | - | - | - | - |
| 4 | purchase | Chuẩn Odoo | models/res_partner.py:33 | Có | 0/0 | - | - | - | - | - | - |
| 5 | xb_account_base | Tùy chỉnh Xboss | models/res_partner.py:55 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |
| 6 | xb_foreign_trade | Tùy chỉnh Xboss | models/res_partner.py:19 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_im_status`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | bus | Chuẩn Odoo | models/res_partner.py:11 | Không | - | im_status | - | - | - | - | - |
| 2 | mail | Chuẩn Odoo | models/res_partner.py:37 | Có | 0/3 | im_status | - | - | - | - | - |
| 3 | ai | Tùy chỉnh Xboss | models/res_partner.py:10 | Có | 2/0 | im_status | - | - | - | - | ghi đè chuẩn |
| 4 | hr_holidays | Chuẩn Odoo | models/res_partner.py:11 | Có | 0/2 | im_status | - | - | - | - | gọi _get_on_leave_ids |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:193 | Có | 0/5 | company_id, lang, type | - | - | - | - | - |
| 2 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:181 | Có | 0/3 | lang | - | - | - | - | ghi đè chuẩn |
| 3 | xb_partner_extend | Tùy chỉnh Xboss | models/res_partner.py:103 | Có | 0/2 | permanent_country_id | - | - | - | - | ghi đè chuẩn; ref base.vn |
| 4 | crm | Chuẩn Odoo | models/res_partner.py:22 | Có | 0/3 | - | - | - | - | - | - |

### `_can_edit_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | portal | Chuẩn Odoo | models/res_partner.py:10 | Không | - | - | - | - | - | - | - |
| 2 | account | Chuẩn Odoo | models/partner.py:736 | Có | 0/0 | - | - | - | - | - | gọi _has_invoice |
| 3 | sale | Chuẩn Odoo | models/res_partner.py:52 | Có | 0/0 | - | - | - | - | - | gọi _has_order |

### `can_edit_vat`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | portal | Chuẩn Odoo | models/res_partner.py:15 | Không | - | - | - | - | - | - | - |
| 2 | account | Chuẩn Odoo | models/partner.py:742 | Có | 0/0 | - | - | - | - | - | gọi _has_invoice |
| 3 | sale | Chuẩn Odoo | models/res_partner.py:61 | Có | 0/0 | - | - | - | - | - | gọi _has_order |

### `_address_fields`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:591 | Không | - | - | - | - | - | - | - |
| 2 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:206 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |

### `_company_dependent_commercial_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:615 | Không | - | - | - | - | - | - | gọi _commercial_fields |
| 2 | product | Chuẩn Odoo | models/res_partner.py:51 | Có | 0/0 | - | - | - | - | - | - |

### `_compute_company_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:557 | Không | - | company_type | - | - | - | - | - |
| 2 | hotfix_cc1_hcm_4 | Tùy chỉnh Xboss | models/res_partner.py:18 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_complete_name`
Decorator: `api.depends('name', 'company_type', 'vat', 'parent_id', 'parent_id.name', 'company_name', 'represent', 'type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:366 | Không | - | complete_name | - | - | - | - | - |
| 2 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:446 | Không | - | complete_name | - | - | - | - | ghi đè chuẩn |

### `_compute_credit_to_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:403 | Không | - | credit_to_invoice | - | - | - | - | - |
| 2 | sale | Chuẩn Odoo | models/res_partner.py:73 | Có | 0/5 | - | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('website_id')`, `api.depends_context('display_website')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:894 | Không | - | - | - | - | - | - | - |
| 2 | website | Chuẩn Odoo | models/res_partner.py:36 | Có | 0/2 | - | - | - | - | - | - |

### `_compute_einvoice_replacement_email`
Decorator: `api.depends('email')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/res_partner.py:23 | Không | - | einvoice_replacement_email | - | - | - | - | - |
| 2 | hotfix_sinvoice_4 | Tùy chỉnh Xboss | models/res_partner.py:12 | Không | - | einvoice_replacement_email | - | - | - | - | - |

### `_compute_partner_share`
Decorator: `api.depends('user_ids.share', 'user_ids.active')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:388 | Không | - | partner_share | - | - | - | - | - |
| 2 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:491 | Có | 0/1 | partner_share | - | - | - | - | ghi đè chuẩn |

### `_display_address`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:1059 | Không | - | - | - | - | - | - | gọi _prepare_display_address |
| 2 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:349 | Có | 0/4 | - | - | - | - | - | ghi đè chuẩn |

### `_display_address_depends`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:1072 | Không | - | - | - | - | - | - | gọi _formatting_address_fields |
| 2 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:314 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `_get_all_addr`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:1108 | Không | - | - | - | - | - | - | - |
| 2 | hr | Chuẩn Odoo | models/res_partner.py:38 | Có | 2/2 | - | - | - | - | - | - |

### `_get_default_address_format`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:1033 | Không | - | - | - | - | - | - | - |
| 2 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:309 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |

### `_get_has_access_to_followup_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:53 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_followup_sale | Tùy chỉnh Xboss | models/res_partner.py:8 | Có | 0/3 | - | - | - | - | - | - |

### `_get_phone_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:169 | Không | - | - | - | - | - | - | - |
| 2 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:439 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_increase_rank`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:775 | Không | - | - | - | 1 | - | - | - |
| 2 | xb_partner_account | Tùy chỉnh Xboss | models/res_partner.py:32 | Có | 0/3 | customer_rank, supplier_rank | - | - | 1 | - | ghi đè chuẩn |

### `_name_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:223 | Có | 0/9 | - | - | - | - | - | - |
| 2 | xb_partner_account | Tùy chỉnh Xboss | models/res_partner.py:68 | Có | 2/0 | - | - | - | - | - | gọi _extend_domain_via_context |

### `address_get`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:979 | Không | - | adr_type, record.type | - | - | - | - | - |
| 2 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:341 | Có | 0/2 | invoice | - | - | - | - | ghi đè chuẩn; gọi _find_company_invoice_address |

### `find_or_create`
Decorator: `api.model`, `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:937 | Không | - | - | tạo ? | - | - | An email is required for find_or_create to work; A valid email is required for find_or_create to work properly. | gọi create |
| 2 | mail | Chuẩn Odoo | models/res_partner.py:90 | Không | - | - | tạo ? | - | - | An email is required for find_or_create to work; %(email)s is not recognized as a valid email. This is required to create a new customer. | **ghi đè không super**; gọi create |

### `google_map_img`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | website | Chuẩn Odoo | models/res_partner.py:14 | Không | - | - | - | - | - | - | - |
| 2 | website_construction_project_page | Tùy chỉnh Xboss | models/res_partner.py:25 | Không | - | - | - | - | 1 | - | **ghi đè không super**; ghi đè chuẩn |

### `google_map_link`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | website | Chuẩn Odoo | models/res_partner.py:27 | Không | - | - | - | - | - | - | - |
| 2 | website_construction_project_page | Tùy chỉnh Xboss | models/res_partner.py:39 | Không | - | - | - | - | - | - | **ghi đè không super**; ghi đè chuẩn |

### `mail_partner_format`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/res_partner.py:216 | Không | - | active, email, id, im_status, is_company, name, type, user, write_date | - | - | - | - | - |
| 2 | hr_holidays | Chuẩn Odoo | models/res_partner.py:27 | Có | 0/3 | out_of_office_date_end | - | - | - | - | - |

### `_asset_difference_search`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:407 | Không | - | - | - | 1 | - | - | - |

### `_auto_init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_base | Tùy chỉnh Xboss | models/res_partner.py:32 | Có | 1/0 | - | - | 1 | - | - | - |

### `_avatar_get_placeholder_path`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:342 | Có | 3/0 | - | - | - | - | - | - |

### `_build_vat_error_message`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:812 | Không | - | - | - | - | - | - | - |

### `_build_vcard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | web | Chuẩn Odoo | models/res_partner.py:46 | Không | - | - | - | - | - | - | - |

### `_check_barcode_unicity`
Decorator: `api.constrains('barcode')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:570 | Không | - | - | - | - | - | Another partner already has this barcode | - |

### `_check_citizen_date`
Decorator: `api.constrains('citizen_issue_date', 'citizen_expiry_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:200 | Không | - | - | - | - | - | Citizen Card's Issue Date must be before Citizen Card's Expiry Date! | - |

### `_check_import_consistency`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:1086 | Không | - | state_id | - | - | - | - | - |

### `_check_mysign_id_unique`
Decorator: `api.constrains('mysign_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mysign | Tùy chỉnh Xboss | models/res_partner.py:11 | Không | - | - | - | - | - | This MySign account is already linked to another partner: %s | - |

### `_check_parent_id`
Decorator: `api.constrains('parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:460 | Không | - | - | - | - | - | You cannot create recursive Partner hierarchies. | - |

### `_check_ref`
Decorator: `api.constrains('ref')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:189 | Không | - | - | - | - | - | Internal Reference must be unique! | - |

### `_check_vat_unique`
Decorator: `api.constrains('vat', 'active')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner_type | Tùy chỉnh Xboss | models/res_partner.py:45 | Không | - | - | - | - | - | A partner with the same Vat ID already exists: %s. Please check again | - |

### `_children_sync`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:679 | Không | - | - | - | - | 2 | - | gọi _address_fields,_commercial_fields |

### `_clean_website`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:707 | Không | - | - | - | - | - | - | - |

### `_commercial_sync_from_company`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:621 | Không | - | - | - | - | - | - | gọi _commercial_fields,_commercial_sync_to_children,_company_dependent_commercial_sync,write |

### `_commercial_sync_to_children`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:652 | Không | - | - | - | - | - | - | gọi _commercial_fields |

### `_company_dependent_commercial_sync`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:631 | Không | - | - | - | - | - | - | gọi _company_dependent_commercial_fields |

### `_compute_active_lang_count`
Decorator: `api.depends('lang')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:371 | Không | - | active_lang_count | - | - | - | - | - |

### `_compute_avatar`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:331 | Có | 1/3 | - | - | - | - | - | - |

### `_compute_avatar_1024`
Decorator: `api.depends('name', 'user_ids.share', 'image_1024', 'is_company', 'type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:316 | Có | 0/0 | - | - | - | - | - | - |

### `_compute_avatar_128`
Decorator: `api.depends('name', 'user_ids.share', 'image_128', 'is_company', 'type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:328 | Có | 0/0 | - | - | - | - | - | - |

### `_compute_avatar_1920`
Decorator: `api.depends('name', 'user_ids.share', 'image_1920', 'is_company', 'type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:312 | Có | 0/0 | - | - | - | - | - | - |

### `_compute_avatar_256`
Decorator: `api.depends('name', 'user_ids.share', 'image_256', 'is_company', 'type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:324 | Có | 0/0 | - | - | - | - | - | - |

### `_compute_avatar_512`
Decorator: `api.depends('name', 'user_ids.share', 'image_512', 'is_company', 'type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:320 | Có | 0/0 | - | - | - | - | - | - |

### `_compute_bank_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:617 | Không | - | bank_account_count | - | - | - | - | - |

### `_compute_billing_type`
Decorator: `api.depends('is_company', 'commercial_partner_id.is_company')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_base | Tùy chỉnh Xboss | models/res_partner.py:47 | Không | - | billing_type | - | - | - | - | - |

### `_compute_certifications_company_count`
Decorator: `api.depends('is_company', 'child_ids.certifications_count')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/res_partner.py:24 | Không | - | certifications_company_count | - | - | - | - | - |

### `_compute_certifications_count`
Decorator: `api.depends('is_company')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/res_partner.py:14 | Không | - | certifications_count | - | - | 1 | - | - |

### `_compute_commercial_company_name`
Decorator: `api.depends('company_name', 'parent_id.is_company', 'commercial_partner_id.name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:440 | Không | - | commercial_company_name | - | - | - | - | - |

### `_compute_commercial_partner`
Decorator: `api.depends('is_company', 'parent_id.commercial_partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:432 | Không | - | commercial_partner_id | - | - | - | - | - |

### `_compute_commercial_transactions`
Decorator: `api.depends('company_type', 'parent_id', 'parent_id.company_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:381 | Không | - | commercial_transactions_ok | - | - | - | - | - |

### `_compute_company_registry`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:445 | Không | - | company_registry | - | - | - | - | - |

### `_compute_construction_ipc_count`
Decorator: `api.depends()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/res_partner.py:10 | Không | - | custom_construction_ipc_count | - | - | - | - | - |

### `_compute_contact_address`
Decorator: `api.depends(lambda self: self._display_address_depends())`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:423 | Không | - | contact_address | - | - | - | - | gọi _display_address_depends |

### `_compute_contact_address_inline`
Decorator: `api.depends('contact_address')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/res_partner.py:31 | Không | - | contact_address_inline | - | - | - | - | - |

### `_compute_days_sales_outstanding`
Decorator: `api.depends('credit')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:465 | Không | - | days_sales_outstanding | - | - | - | - | - |

### `_compute_default_image_path`
Decorator: `api.depends('image_1920', 'type', 'company_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:144 | Không | - | default_image_path | - | - | - | - | - |

### `_compute_domain_partner_type`
Decorator: `api.depends('company_type', 'is_company')`, `api.depends_context('res_partner_search_mode')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner_account | Tùy chỉnh Xboss | models/res_partner.py:76 | Không | - | domain_partner_type | - | - | - | - | - |

### `_compute_dummy_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner_type | Tùy chỉnh Xboss | models/res_partner.py:52 | Không | - | multi_type_ids, parent_type_ids | - | - | - | - | - |

### `_compute_duplicated_bank_account_partners_count`
Decorator: `api.depends('bank_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:657 | Không | - | duplicated_bank_account_partners_count | - | - | - | - | - |

### `_compute_email_formatted`
Decorator: `api.depends('name', 'email')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:524 | Không | - | email_formatted | - | - | - | - | - |

### `_compute_employees_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/res_partner.py:15 | Không | - | employees_count | - | - | - | - | - |

### `_compute_fiscal_country_codes`
Decorator: `api.depends('company_id')`, `api.depends_context('allowed_company_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:344 | Không | - | fiscal_country_codes | - | - | - | - | - |

### `_compute_followup_level_id`
Decorator: `api.depends('followup_previous_level_id', 'folowup_total_overdue')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:132 | Không | - | followup_level_id | - | - | - | - | - |

### `_compute_followup_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:68 | Không | - | followup_aml_ids, followup_move_count, followup_move_ids | - | - | - | - | - |

### `_compute_followup_status`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:149 | Không | - | followup_status | - | - | - | - | gọi _get_amls_overdue |

### `_compute_folowup_total_due`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:83 | Không | - | folowup_total_due, folowup_total_overdue | - | - | - | - | gọi _get_amls_overdue |

### `_compute_get_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:427 | Không | - | self | - | - | - | - | - |

### `_compute_has_access_to_followup`
Decorator: `api.depends('followup_status')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:40 | Không | - | has_access_to_followup | - | - | - | - | gọi _get_has_access_to_followup_domain |

### `_compute_has_unreconciled_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:489 | Không | - | has_unreconciled_entries | - | 1 | - | - | - |

### `_compute_hr_applicants_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment | Tùy chỉnh Xboss | models/res_partner.py:13 | Không | - | hr_applicants_count | - | - | - | - | - |

### `_compute_is_bank`
Decorator: `api.depends('partner_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner_type | Tùy chỉnh Xboss | models/res_partner.py:37 | Không | - | is_bank | - | - | - | - | ref xb_partner_type.partner_type_bank |

### `_compute_is_employee_relative`
Decorator: `api.depends('employee_relative_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_relative | Tùy chỉnh Xboss | models/res_partner.py:20 | Không | - | is_employee_relative | - | - | - | - | - |

### `_compute_is_public`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:715 | Không | - | is_public | - | - | - | - | - |

### `_compute_issue_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | models/res_partner.py:8 | Không | - | issue_count | - | - | - | - | - |

### `_compute_journal_item_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:484 | Không | - | journal_item_count | - | - | - | - | - |

### `_compute_mapping_address`
Decorator: `api.depends('street', 'street2', 'zip', 'city', 'country_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_map | Tùy chỉnh Xboss | models/res_partner.py:58 | Không | - | mapping_address | - | - | - | - | - |

### `_compute_meeting`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | calendar | Chuẩn Odoo | models/res_partner.py:24 | Không | - | - | - | 1 | - | - | - |

### `_compute_meeting_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | calendar | Chuẩn Odoo | models/res_partner.py:19 | Không | - | meeting_count | - | - | - | - | gọi _compute_meeting |

### `_compute_no_store_contact_address`
Decorator: `api.depends(lambda self: self._display_address_depends())`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:161 | Không | - | contact_address_html | - | - | - | - | gọi _display_address_depends |

### `_compute_on_time_rate`
Decorator: `api.depends('purchase_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/res_partner.py:20 | Không | - | on_time_rate | - | - | 2 | - | - |

### `_compute_opportunity_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | crm | Chuẩn Odoo | models/res_partner.py:48 | Không | - | opportunity_count | - | - | - | - | - |

### `_compute_partner_type`
Decorator: `api.depends('company_type', 'type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner_type | Tùy chỉnh Xboss | models/res_partner.py:146 | Không | - | - | - | - | - | - | gọi _compute_single_partner_type |

### `_compute_payment_token_count`
Decorator: `api.depends('payment_token_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/res_partner.py:15 | Không | - | payment_token_count | - | - | - | - | - |

### `_compute_permanent_address`
Decorator: `api.depends('permanent_same_as_contact', 'permanent_street', 'permanent_street_id', 'permanent_ward_id', 'permanent_district_id', 'permanent_state_id', 'permanent_country_id', 'street', 'street_id', 'ward_id', 'district_id', 'state_id', 'country_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner_extend | Tùy chỉnh Xboss | models/res_partner.py:88 | Không | - | permanent_address | - | - | - | - | - |

### `_compute_phone_display`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:172 | Không | - | phone_display | - | - | - | - | gọi _get_phone_fields |

### `_compute_product_pricelist`
Decorator: `api.depends('country_id')`, `api.depends_context('company', 'country_code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/res_partner.py:22 | Không | - | property_product_pricelist | - | - | - | - | - |

### `_compute_property_foreign_trade_partner`
Decorator: `api.depends('country_id')`, `api.depends_context('company', 'allowed_company_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade | Tùy chỉnh Xboss | models/res_partner.py:25 | Không | - | property_foreign_trade_partner | - | - | - | - | - |

### `_compute_purchase_order_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/res_partner.py:13 | Không | - | purchase_order_count | - | - | - | - | - |

### `_compute_relative_employee_ids`
Decorator: `api.depends('employee_relative_ids.employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_relative | Tùy chỉnh Xboss | models/res_partner.py:15 | Không | - | relative_employee_ids | - | - | - | - | - |

### `_compute_request_count`
Decorator: `api.depends()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | machine_repair_management | Tùy chỉnh Xboss | models/res_partner.py:19 | Không | - | request_count | - | - | - | - | - |

### `_compute_rfi_ticket_count`
Decorator: `api.depends('rfi_request_information_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_request_for_information | Tùy chỉnh Xboss | models/res_partner.py:15 | Không | - | rfi_ticket_count | - | - | - | - | - |

### `_compute_sale_order_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/res_partner.py:20 | Không | - | sale_order_count | - | - | - | - | gọi _get_sale_order_domain_count |

### `_compute_same_vat_partner_id`
Decorator: `api.depends('vat', 'company_id', 'company_registry')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:396 | Không | - | same_company_registry_partner_id, same_vat_partner_id | - | - | 1 | - | - |

### `_compute_sanitized_mobile`
Decorator: `api.depends('mobile', 'country_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:435 | Không | - | sanitized_mobile | - | - | - | - | - |

### `_compute_sanitized_phone`
Decorator: `api.depends('phone', 'country_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:430 | Không | - | sanitized_phone | - | - | - | - | - |

### `_compute_show_credit_limit`
Decorator: `api.depends_context('company')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:673 | Không | - | show_credit_limit | - | - | - | - | - |

### `_compute_signature_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/res_partner.py:12 | Không | - | signature_count | - | - | 1 | - | - |

### `_compute_signup_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auth_signup | Chuẩn Odoo | models/res_partner.py:45 | Không | - | signup_url | - | - | 1 | - | - |

### `_compute_signup_valid`
Decorator: `api.depends('signup_token', 'signup_expiration')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auth_signup | Chuẩn Odoo | models/res_partner.py:39 | Không | - | signup_valid | - | - | 1 | - | - |

### `_compute_single_partner_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner_type | Tùy chỉnh Xboss | models/res_partner.py:99 | Không | - | partner_type_id | - | - | - | - | gọi _onchange_partner_type |

### `_compute_supplier_invoice_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:623 | Không | - | supplier_invoice_count | - | - | - | - | - |

### `_compute_task_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/res_partner.py:29 | Không | - | task_count | - | - | - | - | - |

### `_compute_team_id`
Decorator: `api.depends('parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | crm | Chuẩn Odoo | models/res_partner.py:44 | Không | - | team_id | - | - | - | - | - |

### `_compute_tickets_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/res_partner.py:11 | Không | - | tickets_count | - | - | - | - | - |

### `_compute_token`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auth_signup | Chuẩn Odoo | models/res_partner.py:55 | Không | - | signup_token | - | 1 | - | - | - |

### `_compute_tz_offset`
Decorator: `api.depends('tz')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:377 | Không | - | tz_offset | - | - | - | - | - |

### `_compute_use_partner_credit_limit`
Decorator: `api.depends_context('company')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:662 | Không | - | use_partner_credit_limit | - | - | - | - | - |

### `_compute_user_id`
Decorator: `api.depends('parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:382 | Không | - | user_id | - | - | - | - | - |

### `_compute_yy_mm_of_birth`
Decorator: `api.depends('birthday')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner_dob | Tùy chỉnh Xboss | models/res_partner.py:25 | Không | - | dyob, mob, yob | - | - | - | - | - |

### `_create_portal_users`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/res_partner.py:49 | Không | - | - | - | - | 1 | - | - |

### `_credit_debit_get`
Decorator: `api.depends_context('company')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:359 | Không | - | credit, debit | - | 1 | - | - | - |

### `_credit_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:436 | Không | - | - | - | - | - | - | gọi _asset_difference_search |

### `_cron_fill_coordinates`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_map | Tùy chỉnh Xboss | models/res_partner.py:88 | Không | - | - | - | 1 | - | - | ref xb_web_map.ir_cron_fill_coordinates; gọi _prepare_cron_fill_coordinates_domain |

### `_cron_process_followup_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:356 | Không | - | - | - | - | - | - | nuốt lỗi; gọi _get_followup_auto_domain |

### `_custom_import_fields`
Decorator: `property`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_frm | Tùy chỉnh Xboss | models/res_partner.py:7 | Có | 0/0 | - | - | - | - | - | - |

### `_debit_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:440 | Không | - | - | - | - | - | - | gọi _asset_difference_search |

### `_deduce_country_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:957 | Không | - | - | - | - | - | - | - |

### `_default_category`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:189 | Không | - | - | - | - | - | - | - |

### `_email_send`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:975 | Không | - | - | - | - | - | - | - |

### `_ensure_same_company_than_projects`
Decorator: `api.constrains('company_id', 'project_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/res_partner.py:18 | Không | - | - | - | - | - | Partner company cannot be different from its assigned projects' company | - |

### `_ensure_same_company_than_tasks`
Decorator: `api.constrains('company_id', 'task_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project | Chuẩn Odoo | models/res_partner.py:24 | Không | - | - | - | - | - | Partner company cannot be different from its assigned tasks' company | - |

### `_extend_domain_via_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner_account | Tùy chỉnh Xboss | models/res_partner.py:42 | Không | - | - | - | - | - | - | - |

### `_fields_sync`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:663 | Không | - | - | - | - | 1 | - | gọi _children_sync,onchange_parent_id,update_address |

### `_find_accounting_partner`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:677 | Không | - | - | - | - | - | - | - |

### `_find_company`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_inter_company_base | Tùy chỉnh Xboss | models/res_partner.py:7 | Không | - | - | - | - | 1 | - | - |

### `_find_company_invoice_address`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:335 | Không | - | - | - | - | - | - | - |

### `_find_or_create_from_emails`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/res_partner.py:113 | Không | - | - | tạo ? | - | - | - | gọi create |

### `_followup_total_due_search`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:96 | Không | - | - | - | - | - | - | - |

### `_formatting_address_fields`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:596 | Không | - | - | - | - | - | - | gọi _address_fields |

### `_generate_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner_type | Tùy chỉnh Xboss | models/res_partner.py:166 | Không | - | - | - | - | - | - | - |

### `_geo_localize`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base_geolocalize | Chuẩn Odoo | models/res_partner.py:25 | Không | - | - | - | - | - | - | - |

### `_get_address_format`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:1037 | Không | - | - | - | - | - | - | gọi _get_default_address_format |

### `_get_amls_overdue`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:56 | Không | - | - | - | - | - | - | - |

### `_get_company_currency`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:530 | Không | - | currency_id | - | - | 1 | - | - |

### `_get_complete_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:351 | Không | - | - | - | - | 1 | - | - |

### `_get_country_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:1105 | Không | - | - | - | - | - | - | - |

### `_get_current_persona`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/res_partner.py:342 | Không | - | - | - | - | - | - | - |

### `_get_default_country`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:76 | Không | - | - | - | - | - | - | ref base.vn |

### `_get_duplicated_bank_accounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:643 | Không | - | - | - | - | - | - | - |

### `_get_extra_domain_for_partner_field`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:318 | Không | - | - | - | - | 1 | - | - |

### `_get_field_required`
Decorator: `api.depends('partner_type_id', 'parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner_type | Tùy chỉnh Xboss | models/res_partner.py:58 | Không | - | field_required | - | - | - | - | gọi _address_fields,_commercial_fields |

### `_get_followup_auto_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:269 | Không | - | - | - | - | - | - | - |

### `_get_followup_bank`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:195 | Không | - | - | - | - | - | - | - |

### `_get_followup_invoice_grouping_currency`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:229 | Không | - | - | - | - | - | - | gọi _get_followup_invoice_vals |

### `_get_followup_invoice_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:209 | Không | - | - | - | - | - | - | - |

### `_get_followup_mail_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:188 | Không | - | - | - | - | - | - | ref xb_account_followup.mail_template_account_followup_level_0 |

### `_get_geocoder_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_map | Tùy chỉnh Xboss | models/res_partner.py:26 | Không | - | - | - | - | - | - | - |

### `_get_gravatar_image`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:962 | Không | - | - | - | - | - | - | - |

### `_get_inherit_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner_type | Tùy chỉnh Xboss | models/res_partner.py:152 | Không | - | - | - | - | - | - | - |

### `_get_inter_comp_user`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_inter_company_base | Tùy chỉnh Xboss | models/res_partner.py:13 | Không | - | - | - | - | - | - | ref base.user_root; gọi _find_company |

### `_get_mention_suggestions_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/res_partner.py:290 | Không | - | - | - | - | - | - | - |

### `_get_needaction_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/res_partner.py:46 | Không | - | - | - | 1 | - | - | - |

### `_get_next_account_followup_level`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:180 | Không | - | - | - | - | - | - | - |

### `_get_not_full_reconciled_account_move_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_base | Tùy chỉnh Xboss | models/res_partner.py:79 | Không | - | - | - | - | - | - | gọi _get_not_full_reconciled_account_move_lines_domain |

### `_get_not_full_reconciled_account_move_lines_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_base | Tùy chỉnh Xboss | models/res_partner.py:67 | Không | - | - | - | - | - | - | - |

### `_get_on_leave_ids`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_holidays | Chuẩn Odoo | models/res_partner.py:24 | Không | - | - | - | - | - | - | - |

### `_get_other_payable_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_base | Tùy chỉnh Xboss | models/res_partner.py:59 | Không | - | - | - | - | - | - | - |

### `_get_other_receivable_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_base | Tùy chỉnh Xboss | models/res_partner.py:63 | Không | - | - | - | - | - | - | - |

### `_get_partner_type_infos`
Decorator: `api.depends('partner_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner_type | Tùy chỉnh Xboss | models/res_partner.py:81 | Không | - | can_have_parent, parent_is_required | - | - | - | - | - |

### `_get_previous_account_followup_level`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:184 | Không | - | - | - | - | - | - | - |

### `_get_sale_order_domain_count`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/res_partner.py:17 | Không | - | - | - | - | - | - | - |

### `_get_signup_url_for_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auth_signup | Chuẩn Odoo | models/res_partner.py:64 | Không | - | partner.id | - | - | 4 | - | - |

### `_get_street_split`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:307 | Không | - | - | - | - | - | - | - |

### `_get_vcard_file`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | web | Chuẩn Odoo | models/res_partner.py:100 | Không | - | - | - | - | - | - | gọi _build_vcard |

### `_get_view`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:451 | Có | 0/3 | - | - | - | - | - | - |

### `_get_view_cache_key`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/res_partner.py:83 | Có | 0/1 | - | - | - | - | - | - |

### `_handle_first_contact_creation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:697 | Không | - | - | - | - | - | - | gọi _address_fields,_update_fields_values |

### `_has_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:722 | Không | - | - | - | - | 1 | - | - |

### `_has_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/res_partner.py:39 | Không | - | - | - | - | 1 | - | - |

### `_inverse_followup_level_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:144 | Không | - | followup_previous_level_id | - | - | - | - | gọi _get_previous_account_followup_level |

### `_inverse_product_pricelist`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/res_partner.py:27 | Không | - | - | - | - | - | - | - |

### `_inverse_property_foreign_trade_partner`
Decorator: `api.onchange('property_foreign_trade_partner', 'country_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade | Tùy chỉnh Xboss | models/res_partner.py:30 | Không | - | property_stock_customer | - | - | - | - | ref stock.stock_location_customers,xb_foreign_trade.xb_stock_location_customers_export |

### `_inverse_token`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auth_signup | Chuẩn Odoo | models/res_partner.py:60 | Không | - | - | - | 1 | - | - | - |

### `_inverse_use_partner_credit_limit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:667 | Không | - | credit_limit | - | - | - | - | - |

### `_invoice_total`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:443 | Không | - | total_invoiced | - | - | - | - | - |

### `_is_foreigner`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_base | Tùy chỉnh Xboss | models/res_partner.py:8 | Không | - | - | - | - | - | - | - |

### `_join_address_parts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner_extend | Tùy chỉnh Xboss | models/res_partner.py:70 | Không | - | - | - | - | - | - | - |

### `_load_records_create`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:818 | Có | 0/5 | - | - | - | 1 | - | gọi _address_fields,_commercial_fields |

### `_mail_get_partners`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/res_partner.py:60 | Không | - | - | - | - | - | - | - |

### `_merge_method`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:949 | Có | 1/0 | - | - | - | 1 | Partners that are used in hashed entries cannot be merged. | - |

### `_message_fetch_failed`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/res_partner.py:250 | Không | - | - | - | - | 1 | - | - |

### `_message_get_default_recipients`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/res_partner.py:69 | Không | - | - | - | - | - | - | - |

### `_message_get_suggested_recipients`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/res_partner.py:63 | Có | 0/2 | - | - | - | - | - | - |

### `_next_reminder_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:250 | Không | - | followup_level_id, property_followup_next_reminder_date | - | - | - | - | - |

### `_onchange_company_id`
Decorator: `api.onchange('parent_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:519 | Không | - | company_id | - | - | - | - | - |

### `_onchange_country_id`
Decorator: `api.onchange('country_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:504 | Không | - | state_id | - | - | - | - | - |

### `_onchange_mobile_validation`
Decorator: `api.onchange('mobile', 'country_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | phone_validation | Chuẩn Odoo | models/res_partner.py:17 | Không | - | mobile | - | - | - | - | - |

### `_onchange_parent_id_for_lang`
Decorator: `api.onchange('parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:497 | Không | - | lang | - | - | - | - | - |

### `_onchange_partner_type`
Decorator: `api.onchange('partner_type_id', 'parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner_type | Tùy chỉnh Xboss | models/res_partner.py:131 | Không | - | company_id, company_name, company_type, type, user_id | - | - | - | - | gọi _get_inherit_values |

### `_onchange_permanent_country_id`
Decorator: `api.onchange('permanent_country_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner_extend | Tùy chỉnh Xboss | models/res_partner.py:165 | Không | - | permanent_district_id, permanent_state_id, permanent_street_id, permanent_ward_id | - | - | - | - | - |

### `_onchange_permanent_district_id`
Decorator: `api.onchange('permanent_district_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner_extend | Tùy chỉnh Xboss | models/res_partner.py:184 | Không | - | permanent_street_id, permanent_ward_id | - | - | - | - | - |

### `_onchange_permanent_state_id`
Decorator: `api.onchange('permanent_state_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner_extend | Tùy chỉnh Xboss | models/res_partner.py:175 | Không | - | permanent_district_id, permanent_street_id, permanent_ward_id | - | - | - | - | - |

### `_onchange_phone_validation`
Decorator: `api.onchange('phone', 'country_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | phone_validation | Chuẩn Odoo | models/res_partner.py:12 | Không | - | phone | - | - | - | - | - |

### `_onchange_state`
Decorator: `api.onchange('state_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:509 | Không | - | country_id | - | - | - | - | - |

### `_onchange_sync_permanent`
Decorator: `api.onchange('permanent_same_as_contact', 'country_id', 'state_id', 'district_id', 'ward_id', 'street_id', 'street')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner_extend | Tùy chỉnh Xboss | models/res_partner.py:159 | Không | - | - | - | - | - | - | - |

### `_order`
Decorator: `property`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:350 | Có | 0/4 | - | - | - | - | - | - |

### `_populate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | populate/res_partner.py:123 | Có | 0/2 | - | - | - | - | - | gọi _populate_set_companies |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | populate/res_partner.py:21 | Không | - | - | - | - | - | - | ref base.be,base.us,base.in,base.main_company |

### `_populate_set_companies`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | populate/res_partner.py:129 | Không | - | parent_id | - | - | - | - | - |

### `_prepare_cron_fill_coordinates_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_map | Tùy chỉnh Xboss | models/res_partner.py:74 | Không | - | - | - | - | - | - | - |

### `_prepare_display_address`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:1040 | Không | - | - | - | - | - | - | gọi _formatting_address_fields,_get_address_format,_get_country_name |

### `_process_followup_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:348 | Không | - | - | - | - | - | - | gọi _next_reminder_date,_schedule_activity,_send_auto_followup_mail |

### `_retrieve_partner`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:910 | Không | - | - | - | - | - | - | gọi _retrieve_partner_with_name,_retrieve_partner_with_phone_mail,_retrieve_partner_with_vat |

### `_retrieve_partner_with_name`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:905 | Không | - | - | - | - | - | - | - |

### `_retrieve_partner_with_phone_mail`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:888 | Không | - | - | - | - | - | - | - |

### `_retrieve_partner_with_vat`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:840 | Không | - | - | - | 1 | - | - | - |

### `_run_vat_test`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:795 | Không | - | - | - | - | - | - | - |

### `_schedule_activity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:335 | Không | - | - | - | - | - | - | activity_schedule |

### `_search_contact_address_html`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:134 | Không | - | - | - | - | - | - | - |

### `_search_followup_status`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:167 | Không | - | - | - | - | - | - | gọi _get_has_access_to_followup_domain |

### `_search_folowup_total_due`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:89 | Không | - | - | - | - | - | - | gọi _followup_total_due_search |

### `_search_folowup_total_overdue`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:93 | Không | - | - | - | - | - | - | gọi _followup_total_due_search |

### `_search_has_access_to_followup`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:46 | Không | - | - | - | - | - | Operation not supported | gọi _get_has_access_to_followup_domain |

### `_search_mention_suggestions`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/res_partner.py:300 | Không | - | - | - | - | - | - | - |

### `_search_phone_display`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:137 | Không | - | - | - | - | - | - | gọi _get_phone_fields |

### `_send_auto_followup_mail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:321 | Không | - | - | - | - | - | - | - |

### `_set_calendar_last_notif_ack`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | calendar | Chuẩn Odoo | models/res_partner.py:83 | Không | - | calendar_last_notif_ack | - | - | - | - | - |

### `_signup_retrieve_partner`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auth_signup | Chuẩn Odoo | models/res_partner.py:159 | Không | - | - | - | 1 | - | Signup token '%s' is not valid; Signup token '%s' is no longer valid | - |

### `_sync_permanent_from_contact`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner_extend | Tùy chỉnh Xboss | models/res_partner.py:147 | Không | - | permanent_country_id, permanent_district_id, permanent_state_id, permanent_street, permanent_street_id, permanent_ward_id | - | - | - | - | - |

### `_ticket_count`
Decorator: `api.depends('construction_ticket_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_issue_tracking | Tùy chỉnh Xboss | models/res_partner.py:20 | Không | - | issue_ticket_count | - | - | - | - | nuốt lỗi |

### `_unlink_except_group_hr_user`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_relative | Tùy chỉnh Xboss | models/res_partner.py:25 | Không | - | - | - | - | - | Only users having HR Officer access rights will be able to delete the employee's relatives | - |

### `_unlink_except_user`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:803 | Không | - | - | - | - | 2 | -; You cannot delete contacts linked to an active user. Ask an administrator to archive their associated user first.  Linked active users : %(names)s | - |

### `_unlink_if_partner_in_account_move`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:762 | Không | - | - | - | - | 1 | The partner cannot be deleted because it is used in Accounting | - |

### `_unlink_if_partner_in_purchase_order`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/res_partner.py:50 | Không | - | - | - | - | 1 | The partner cannot be deleted because it is used as a dropship address | - |

### `_update_fields_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:575 | Không | - | fname | - | - | - | One2Many fields cannot be synchronized as part of `commercial_fields` or `address fields` | - |

### `_update_latitude_longitude`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_map | Tùy chỉnh Xboss | models/res_partner.py:19 | Không | - | date_localization, partner_latitude, partner_longitude | - | - | - | - | gọi write |

### `_update_property_stock_customer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade | Tùy chỉnh Xboss | models/res_partner.py:36 | Không | - | - | - | - | 6 | - | ref xb_foreign_trade.xb_stock_location_customers_export,stock.stock_location_customers |

### `_voip_sanitization`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner | Tùy chỉnh Xboss | models/res_partner.py:399 | Không | - | - | - | - | - | - | - |

### `_write_company_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:561 | Không | - | is_company | - | - | - | - | - |

### `action_approve_contact`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_contact_approval | Tùy chỉnh Xboss | models/res_partner.py:40 | Không | - | approver_id, state | - | - | - | You do not have the access right to Contacts Approval. Please contact your administrator. | gọi write |

### `action_cancel_contact`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_contact_approval | Tùy chỉnh Xboss | models/res_partner.py:54 | Không | - | approver_id, state | - | - | - | You do not have the access right to Contacts Approval. Please contact your administrator. | gọi write |

### `action_open_employees`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/res_partner.py:19 | Không | - | - | - | - | - | - | mở hr.employee,hr.employee |

### `action_open_followup`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:287 | Không | - | default_is_email, default_template_id, default_use_template | - | - | - | - | ref xb_account_followup.followup_manual_reminder_wizard_form; mở followup.manual.reminder; gọi _get_followup_mail_template |

### `action_process_auto_followups`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:317 | Không | - | - | - | - | - | - | - |

### `action_reset_contact`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_contact_approval | Tùy chỉnh Xboss | models/res_partner.py:68 | Không | - | approver_id, state | - | - | - | You do not have the access right to Contacts Approval. Please contact your administrator. | gọi write |

### `action_rfi_show_ticket`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_request_for_information | Tùy chỉnh Xboss | models/res_partner.py:36 | Không | - | domain | - | - | - | - | - |

### `action_signup_prepare`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auth_signup | Chuẩn Odoo | models/res_partner.py:120 | Không | - | - | - | - | - | - | gọi signup_prepare |

### `action_view_applicants`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment | Tùy chỉnh Xboss | models/res_partner.py:19 | Không | - | context, domain, res_id, views | - | - | - | - | ref hr_recruitment.crm_case_form_view_job |

### `action_view_certifications`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | survey | Chuẩn Odoo | models/res_partner.py:27 | Không | - | - | - | - | - | - | - |

### `action_view_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:275 | Không | - | domain, res_id, views | - | - | - | - | ref account.view_move_form |

### `action_view_opportunity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | crm | Chuẩn Odoo | models/res_partner.py:67 | Không | - | - | - | - | - | - | - |

### `action_view_partner_invoices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:687 | Không | - | - | - | - | - | - | - |

### `action_view_partner_with_same_bank`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:698 | Không | - | - | - | - | - | - | gọi _get_duplicated_bank_accounts |

### `action_view_rfi_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_request_for_information | Tùy chỉnh Xboss | models/res_partner.py:46 | Không | - | - | - | - | - | - | - |

### `action_view_sale_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/res_partner.py:67 | Không | - | - | - | - | - | - | - |

### `action_view_tickets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/res_partner.py:17 | Không | - | context, domain | - | - | - | - | - |

### `copy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:464 | Có | 4/0 | - | - | - | - | - | - |

### `create_company`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:856 | Không | - | child_ids, parent_id | tạo ? | - | - | - | gọi _address_fields,_update_fields_values,create,write |

### `fetch_coordinate_from_address`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_map | Tùy chỉnh Xboss | models/res_partner.py:129 | Không | - | - | - | - | - | - | gọi geo_find |

### `geo_find`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_map | Tùy chỉnh Xboss | models/res_partner.py:35 | Không | - | - | - | - | 1 | - | gọi _get_geocoder_context |

### `geo_localize`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base_geolocalize | Chuẩn Odoo | models/res_partner.py:34 | Không | - | date_localization, partner_latitude, partner_longitude | - | - | - | - | gọi _geo_localize |

### `get_attendee_detail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | calendar | Chuẩn Odoo | models/res_partner.py:58 | Không | - | - | - | - | - | - | - |

### `get_company_info_from_vat`
Decorator: `api.onchange('vat')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | advanced_company_tax_vietnam | Tùy chỉnh Xboss | models/res_partner.py:20 | Không | - | name, phone, street | - | - | - | - | - |

### `get_date_range_str`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_followup | Tùy chỉnh Xboss | models/res_partner.py:245 | Không | - | - | - | - | - | - | - |

### `get_import_templates`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:1079 | Không | - | - | - | - | - | - | - |

### `get_mention_suggestions`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/res_partner.py:280 | Không | - | - | - | - | - | - | gọi _get_mention_suggestions_domain,_search_mention_suggestions |

### `get_mention_suggestions_from_channel`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/discuss/res_partner.py:53 | Không | - | - | - | - | - | - | gọi _get_mention_suggestions_domain,_search_mention_suggestions |

### `get_partner_localisation_fields_required_to_invoice`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:824 | Không | - | - | - | - | - | - | - |

### `im_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/res_partner.py:320 | Không | - | - | - | - | - | - | - |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auth_signup | Chuẩn Odoo | models/res_partner.py:33 | Có | 0/1 | - | - | 1 | - | - | - |

### `main_partner`
Decorator: `api.model`, `api.returns('self')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:1028 | Không | - | - | - | - | - | - | ref base.main_partner |

### `mark_as_reconciled`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:526 | Không | - | last_time_entries_checked | - | - | 1 | - | - |

### `name_create`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:913 | Không | - | - | tạo ? | - | - | Couldn't create contact without email address! | gọi create |

### `onchange_company_type`
Decorator: `api.onchange('company_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:566 | Không | - | is_company | - | - | - | - | - |

### `onchange_email`
Decorator: `api.onchange('email')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:514 | Không | - | - | - | - | - | - | gọi _get_gravatar_image |

### `onchange_parent_id`
Decorator: `api.onchange('parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:472 | Không | - | value, warning | - | - | - | - | gọi _address_fields |

### `open_commercial_entity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:870 | Không | - | - | - | - | - | - | mở res.partner |

### `open_parent`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:880 | Không | - | - | - | - | - | - | ref base.view_partner_address_form; mở res.partner |

### `open_partner_ledger`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/res_partner.py:9 | Không | - | - | - | - | - | - | - |

### `open_repair_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | machine_repair_management | Tùy chỉnh Xboss | models/res_partner.py:25 | Không | - | - | - | - | - | - | - |

### `open_signatures`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign | Tùy chỉnh Xboss | models/res_partner.py:18 | Không | - | - | - | - | - | - | mở sign.request |

### `schedule_meeting`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | calendar | Chuẩn Odoo | models/res_partner.py:87 | Không | - | - | - | - | - | - | gọi _compute_meeting |

### `search_for_channel_invite`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/discuss/res_partner.py:20 | Không | - | - | - | - | - | - | - |

### `show_changeorder`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order | Tùy chỉnh Xboss | models/res_partner.py:11 | Không | - | domain | - | - | - | - | - |

### `show_construction_ipc_contractor`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/res_partner.py:24 | Không | - | domain | - | - | - | - | - |

### `show_ticket`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_issue_tracking | Tùy chỉnh Xboss | models/res_partner.py:56 | Không | - | domain | - | - | - | - | - |

### `signup_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auth_signup | Chuẩn Odoo | models/res_partner.py:143 | Không | - | signup_expiration, signup_token, signup_type | - | - | - | - | gọi write |

### `signup_get_auth_param`
Decorator: `api.private`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auth_signup | Chuẩn Odoo | models/res_partner.py:124 | Không | - | - | - | - | 1 | - | - |

### `signup_prepare`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auth_signup | Chuẩn Odoo | models/res_partner.py:146 | Không | - | signup_expiration, signup_token, signup_type | - | - | - | - | gọi _signup_retrieve_partner |

### `signup_retrieve_info`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | auth_signup | Chuẩn Odoo | models/res_partner.py:180 | Không | - | email, login, name, token | - | - | - | - | gọi _signup_retrieve_partner |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_knowledge | Tùy chỉnh Xboss | models/res_partner.py:11 | Có | 1/0 | - | - | - | 1 | - | - |

### `update_address`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:600 | Có | 1/0 | - | - | - | - | - | gọi _address_fields |

### `update_latitude_longitude`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_web_map | Tùy chỉnh Xboss | models/res_partner.py:111 | Không | - | - | - | - | 1 | - | - |

### `update_new_ref`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner_type | Tùy chỉnh Xboss | models/res_partner.py:201 | Không | - | ref | - | - | - | - | gọi _generate_code |

### `view_header_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_partner.py:1018 | Có | 1/0 | - | - | - | - | - | - |

### `web_search_read`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner_account | Tùy chỉnh Xboss | models/res_partner.py:61 | Có | 2/0 | - | - | - | - | - | gọi _extend_domain_via_context |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| xb_partner | models/res_partner.py:67 | `Partner` | `_prepare_display_address` | `_prepare_display_address` | res.partner |
| xb_partner | models/res_partner.py:68 | `Partner` | `_compute_contact_address` | `_compute_contact_address` | res.partner |
| xb_partner | models/res_partner.py:69 | `Partner` | `onchange_company_type` | `onchange_company_type` | res.partner |
| xb_partner | models/res_partner.py:70 | `Partner` | `_write_company_type` | `_write_company_type` | res.partner |
| hotfix_cc1_hcm_4 | models/res_partner.py:9 | `XbBaseResPartner` | `create` | `create` | res.partner |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_partner_form | Customers | kanban,tree,form | - | {'res_partner_search_mode': 'customer'} | base |
| action_partner_customer_form | Customers | kanban,tree,form | [] | {'res_partner_search_mode': 'customer', 'default_is_company': True} | base |
| action_partner_supplier_form | Vendors | kanban,tree,form | [] | {'res_partner_search_mode': 'supplier', 'default_is_company': True} | base |
| action_contacts | Contacts | kanban,tree,form,activity | - | {'default_is_company': True} | contacts |
| res_partner_action_customer | Customers | kanban,tree,form | - | {'search_default_customer': 1,'res_partner_search_mode': 'customer', 'default_is_company': True, 'default_customer_rank': 1} | account |
| res_partner_action_supplier | Vendors | kanban,tree,form | - | {'search_default_supplier': 1,'res_partner_search_mode': 'supplier', 'default_is_company': True, 'default_supplier_rank': 1} | account |
| website.visitor_partner_action | Partners | tree,form | [('visitor_ids', 'in', [active_id])] | - | website |
| res_partner_followup_report_action | Follow-up Reports | tree,form | [('has_access_to_followup', '=', True)] | {'search_default_ftr_has_overdue': 1} | xb_account_followup |
| action_partner_contractor_form | Contractors | kanban,tree,form | [] | {'search_default_supplier': 1,'default_customer': 0,'default_supplier': 1} | odoo_job_costing_management |
| action_subcontractor_vendor | Subcontractor Vendors | kanban,tree,form | [] | {'search_default_supplier': 1,'default_customer': 0,'default_supplier': 1} | job_order_subcontracting |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| res_partner_menu_contacts | Contacts | menu_contacts | - | contacts |
| menu_account_customer | Customers | - | - | account |
| menu_account_supplier | Vendors | - | - | account |
| res_partner_menu_customer | Customers | crm_menu_sales | - | crm |
| menu_procurement_management_supplier_name | Vendors | menu_procurement_management | - | purchase |
| menu_follow_report | Follow-up Reports | - | - | xb_account_followup |
| res_partner_followup_report_menu | - | account.menu_finance_receivables | xb_account_followup.group_followup_user | xb_account_followup |
| res_partner_menu | - | - | sales_team.group_sale_salesman | sale |
| menu_item_contractors | Sub Contractors | job_cost_sub_contractors | - | odoo_job_costing_management |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| report_followup | Followup Report | qweb-pdf | xb_account_followup.report_followup_receivable | - | xb_account_followup |

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| ir_cron_fill_coordinates | Geo Localization: coordinate filling | 1 days | - | model._cron_fill_coordinates() | xb_web_map |
| ir_cron_auto_followup_report | Process followup | 1 days | - | model._cron_process_followup_report() | xb_account_followup |

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| download_contact | Download (vCard) | code | model_res_partner | web |
| res_partner_new_ref | Refresh Partner Code | code | base.model_res_partner | xb_partner_type |
| action_server_process_auto_followups | Process Auto Follow-ups Report | code | model_res_partner | xb_account_followup |
| action_contacts_manager_approval | Approve | code | model_res_partner | odoo_contact_approval |
| action_contacts_manager_cancel | Cancel | code | model_res_partner | odoo_contact_approval |

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| mail_template_account_followup_level_0 | Account Follow-up | Reminder day {{object.get_date_range_str()}}: Outstanding Payments Due | - | {{ object.id }} | xb_account_followup |
| mail_template_account_followup_level_1 | Account Follow-up: First Reminder | {{ (object.company_id or user.company_id).name }} Payment Reminder - {{ object.is_company and object.commercial_company_name or object.name }} | - | {{ object.id }} | xb_account_followup |
| mail_template_account_followup_level_2 | Account Follow-up: Second Reminder | {{ (object.company_id or user.company_id).name }} Payment Reminder - {{ object.is_company and object.commercial_company_name or object.name }} | - | {{ object.id }} | xb_account_followup |
| mail_template_account_followup_level_3 | Account Follow-up: Third Reminder | {{ (object.company_id or user.company_id).name }} Payment Reminder - {{ object.is_company and object.commercial_company_name or object.name }} | - | {{ object.id }} | xb_account_followup |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| res_partner_rule | res.partner company | ['\|', '\|', ('partner_share', '=', False), ('company_id', 'parent_of', company_ids), ('company_id', '=', False)] | - | - | base |
| res_partner_portal_public_rule | res_partner: portal/public: read access on my commercial partner | [('id', 'child_of', user.commercial_partner_id.id)] | ['base.group_portal', 'base.group_public'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | base |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `group_public` | R--- | base |
| `group_portal` | R--- | base |
| `group_partner_manager` | RWCD | base |
| `group_user` | R--- | base |
| `account.group_account_manager` | R--- | account |
| `sales_team.group_sale_manager` | R--- | crm |
| `sales_team.group_sale_salesman` | RWC- | crm |
| `group_hr_recruitment_user` | RWCD | hr_recruitment |
| `project.group_project_user` | R--- | project |
| `stock.group_stock_manager` | RWC- | stock |
| `group_purchase_user` | R--- | purchase |
| `group_purchase_manager` | RWC- | purchase |
| `sales_team.group_sale_salesman` | R--- | sale |
| `sales_team.group_sale_manager` | RWC- | sale |
| `project.group_project_user` | RWC- | odoo_job_costing_management |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `base.group_portal` | Portal | - |
| `base.group_public` | Public | - |
| `base.group_partner_manager` | Contact Creation | - |
| `base.base.group_portal` | - | - |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `sales_team.group_sale_salesman` | User: Own Documents Only | base.group_user |
| `sales_team.group_sale_manager` | Administrator | group_sale_salesman_all_leads, mail.group_mail_template_editor |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `account.group_account_manager` | Billing Administrator | group_account_invoice |
| `hr_recruitment.group_hr_recruitment_user` | Officer: Manage all applicants | hr.group_hr_user, group_hr_recruitment_interviewer |
| `hr_recruitment.base.group_user` | - | hr_recruitment.group_applicant_cv_display |
| `project.base.group_user` | - | group_project_milestone |
| `project.base.group_portal` | - | group_project_milestone |
| `project.group_project_user` | User | base.group_user |
| `stock.base.group_user` | - | stock.group_production_lot |
| `stock.base.group_portal` | - | stock.group_production_lot |
| `stock.group_stock_manager` | Administrator | group_stock_user |
| `website.base.group_public` | - | website.website_page_controller_expose |
| `website.base.group_portal` | - | website.website_page_controller_expose |
| `purchase.group_purchase_user` | User | base.group_user |
| `purchase.group_purchase_manager` | Administrator | group_purchase_user |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `xb_account_accountant.account.group_account_manager` | Administrator | account.group_account_invoice, account.group_account_user |
| `xb_hr_recruitment_request.xb_hr_recruitment_request.group_user` | Recruitment Request Users | base.group_user |
| `xb_hr_recruitment_request.hr_recruitment.group_hr_recruitment_user` | - | xb_hr_recruitment_request.group_user |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `xb_account_asset.account.group_account_manager` | - | group_asset_manager |
| `sale_timesheet.base.group_user` | - | uom.group_uom |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_web_map/models/res_partner.py:88 _cron_fill_coordinates | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | xb_partner/models/res_partner.py:439 _get_phone_fields | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | website_construction_project_page/models/res_partner.py:25 google_map_img | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | website_construction_project_page/models/res_partner.py:39 google_map_link | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | xb_account_base/models/res_partner.py:32 _auto_init | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| monkey_patch | Cao | xb_partner/models/res_partner.py:67 | Gán thay hàm Partner._prepare_display_address = _prepare_display_address: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_partner/models/res_partner.py:68 | Gán thay hàm Partner._compute_contact_address = _compute_contact_address: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_partner/models/res_partner.py:69 | Gán thay hàm Partner.onchange_company_type = onchange_company_type: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_partner/models/res_partner.py:70 | Gán thay hàm Partner._write_company_type = _write_company_type: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_cc1_hcm_4/models/res_partner.py:9 | Gán thay hàm XbBaseResPartner.create = create: thay toàn bộ hàm, không theo thứ tự kế thừa |
| env_ref | Trung bình | xb_partner_extend/models/res_partner.py:103 default_get | Tham chiếu cứng: base.vn |
| sudo | Trung bình | xb_sign/models/res_partner.py:34 write | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_inter_company_base/models/res_partner.py:7 _find_company | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_inter_company_base/models/res_partner.py:13 _get_inter_comp_user | Tham chiếu cứng: base.user_root |
| sudo | Trung bình | xb_web_map/models/res_partner.py:35 geo_find | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_web_map/models/res_partner.py:88 _cron_fill_coordinates | Tham chiếu cứng: xb_web_map.ir_cron_fill_coordinates |
| sudo | Trung bình | xb_web_map/models/res_partner.py:111 update_latitude_longitude | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_partner/models/res_partner.py:76 _get_default_country | Tham chiếu cứng: base.vn |
| sudo | Trung bình | xb_partner/models/res_partner.py:318 _get_extra_domain_for_partner_field | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_knowledge/models/res_partner.py:11 unlink | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_partner_type/models/res_partner.py:37 _compute_is_bank | Tham chiếu cứng: xb_partner_type.partner_type_bank |
| sudo | Trung bình | xb_sign/models/res_partner.py:12 _compute_signature_count | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_partner_account/models/res_partner.py:32 _increase_rank | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | website_construction_project_page/models/res_partner.py:25 google_map_img | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_account_followup/models/res_partner.py:188 _get_followup_mail_template | Tham chiếu cứng: xb_account_followup.mail_template_account_followup_level_0 |
| env_ref | Trung bình | xb_account_followup/models/res_partner.py:275 action_view_moves | Tham chiếu cứng: account.view_move_form |
| env_ref | Trung bình | xb_account_followup/models/res_partner.py:287 action_open_followup | Tham chiếu cứng: xb_account_followup.followup_manual_reminder_wizard_form |
| silent_except | Trung bình | xb_account_followup/models/res_partner.py:356 _cron_process_followup_report | Bắt lỗi rồi bỏ qua im lặng |
| env_ref | Trung bình | xb_hr_recruitment/models/res_partner.py:19 action_view_applicants | Tham chiếu cứng: hr_recruitment.crm_case_form_view_job |
| env_ref | Trung bình | xb_foreign_trade/models/res_partner.py:30 _inverse_property_foreign_trade_partner | Tham chiếu cứng: stock.stock_location_customers, xb_foreign_trade.xb_stock_location_customers_export |
| sudo | Trung bình | xb_foreign_trade/models/res_partner.py:36 _update_property_stock_customer | Chạy quyền hệ thống (6 chỗ) |
| env_ref | Trung bình | xb_foreign_trade/models/res_partner.py:36 _update_property_stock_customer | Tham chiếu cứng: xb_foreign_trade.xb_stock_location_customers_export, stock.stock_location_customers |
| silent_except | Trung bình | construction_contracting_issue_tracking/models/res_partner.py:20 _ticket_count | Bắt lỗi rồi bỏ qua im lặng |
| stacked_overrides | Trung bình | write | 5 module Xboss lần lượt ghi đè hàm này (xb_users, xb_partner, xb_partner_extend, xb_partner_type, xb_sign); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | create | 5 module Xboss lần lượt ghi đè hàm này (xb_users, xb_partner, xb_partner_extend, xb_partner_type, xb_partner_account); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| field_not_on_view | Thấp | ai/models/res_partner.py:8 | Trường agent_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_web_map/models/res_partner.py:13 | Trường mapping_address không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_web_map/models/res_partner.py:15 | Trường failed_coordinate_filling_times không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_partner/models/res_partner.py:91 | Trường sanitized_phone không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_partner/models/res_partner.py:92 | Trường sanitized_mobile không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_employee_relative/models/res_partner.py:12 | Trường is_employee_relative không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_partner_extend/models/res_partner.py:61 | Trường group_subsidiary_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_partner_type/models/res_partner.py:17 | Trường multi_type_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_partner_type/models/res_partner.py:18 | Trường parent_type_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_partner_type/models/res_partner.py:22 | Trường child_partner_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | vehicle_booking/models/res_partner.py:8 | Trường fuel_card không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_helpdesk/models/res_partner.py:8 | Trường ticket_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_followup/models/res_partner.py:19 | Trường followup_move_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_followup/models/res_partner.py:21 | Trường followup_previous_level_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_followup/models/res_partner.py:32 | Trường has_access_to_followup không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_recruitment/models/res_partner.py:7 | Trường hr_applicant_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_partner_patch_upgrade/models/res_partner.py:9 | Trường grade_id không có trên view nào đã quét |
| overrides_core | Thông tin | xb_partner/models/res_partner.py:181 default_get | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_partner_extend/models/res_partner.py:103 default_get | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_partner/models/res_partner.py:446 _compute_complete_name | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_partner/models/res_partner.py:491 _compute_partner_share | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_cc1_hcm_4/models/res_partner.py:18 _compute_company_type | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_partner/models/res_partner.py:206 _address_fields | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_base/models/res_partner.py:55 _commercial_fields | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_foreign_trade/models/res_partner.py:19 _commercial_fields | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_users/models/res_partner.py:14 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_partner/models/res_partner.py:388 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_partner_extend/models/res_partner.py:126 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_partner_type/models/res_partner.py:205 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sign/models/res_partner.py:34 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_users/models/res_partner.py:8 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_partner/models/res_partner.py:212 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_partner_extend/models/res_partner.py:115 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_partner_type/models/res_partner.py:182 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_partner_account/models/res_partner.py:12 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_partner/models/res_partner.py:341 address_get | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_partner/models/res_partner.py:309 _get_default_address_format | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_partner/models/res_partner.py:349 _display_address | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_partner/models/res_partner.py:314 _display_address_depends | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | ai/models/res_partner.py:10 _compute_im_status | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_partner_account/models/res_partner.py:32 _increase_rank | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | website_construction_project_page/models/res_partner.py:25 google_map_img | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | website_construction_project_page/models/res_partner.py:39 google_map_link | Ghi đè hàm chuẩn Odoo |
| cron | Thông tin | xb_web_map/data/scheduler_data.xml | Cron Geo Localization: coordinate filling (1 days) |
| cron | Thông tin | xb_account_followup/data/service_cron.xml | Cron Process followup (1 days) |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: oris_hub

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. base (models/res_partner.py:781), Chuẩn Odoo, gọi super
  2. xb_users (models/res_partner.py:8), Tùy chỉnh Xboss, gọi super
  3. xb_partner (models/res_partner.py:212), Tùy chỉnh Xboss, gọi super
  4. xb_partner_extend (models/res_partner.py:115), Tùy chỉnh Xboss, gọi super
  5. xb_partner_type (models/res_partner.py:182), Tùy chỉnh Xboss, gọi super
  6. account (models/partner.py:749), Chuẩn Odoo, gọi super
  7. xb_partner_account (models/res_partner.py:12), Tùy chỉnh Xboss, gọi super
- Hàm phụ được gọi: _check_import_consistency; _clean_website; _get_inherit_values
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Reset

- Điểm vào: Reset (hàm action_reset_contact)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. odoo_contact_approval (models/res_partner.py:68), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: You do not have the access right to Contacts Approval. Please contact your administrator.
- Hàm phụ được gọi: write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Cancel

- Điểm vào: Cancel (hàm action_cancel_contact)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. odoo_contact_approval (models/res_partner.py:54), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: You do not have the access right to Contacts Approval. Please contact your administrator.
- Hàm phụ được gọi: write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Approve

- Điểm vào: Approve (hàm action_approve_contact)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. odoo_contact_approval (models/res_partner.py:40), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: You do not have the access right to Contacts Approval. Please contact your administrator.
- Hàm phụ được gọi: write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### show_ticket

- Điểm vào: show_ticket (hàm show_ticket)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. construction_contracting_issue_tracking (models/res_partner.py:56), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### show_construction_ipc_contractor

- Điểm vào: show_construction_ipc_contractor (hàm show_construction_ipc_contractor)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. ipc_interim_payment_certificates_odoo (models/res_partner.py:24), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Change order

- Điểm vào: Change order (hàm show_changeorder)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. construction_contracting_change_order (models/res_partner.py:11), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### open_signatures

- Điểm vào: open_signatures (hàm open_signatures)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_sign (models/res_partner.py:18), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
