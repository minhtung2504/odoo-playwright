# Hồ sơ kỹ thuật: `construction.change.order`

Mô tả: Change Order  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`, `portal.mixin`  
Thuộc tính: _description=Change Order, _order=id desc

## Số liệu

- Trường: 43 (Xboss 43, chuẩn bị sửa 0)
- Hàm: 24 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 13 (Xboss 13); báo cáo 1; cron 0; record rule 3
- Phát hiện: {'Cao': 0, 'Trung bình': 3, 'Thấp': 2, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| construction_contracting_change_order | Tùy chỉnh Xboss | define | models/construction_change_order.py:8 |
| construction_contracting_change_order_sign | Tùy chỉnh Xboss | extend | models/construction_change_order.py:7 |
| job_order_subcontracting_extend | Tùy chỉnh Xboss | extend | models/construction_change_order.py:5 |
| sale_customer_contract_extend | Tùy chỉnh Xboss | extend | models/change_order.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| State | `state` | Selection | Tùy chỉnh Xboss | - | True | draft | - | `draft` = Draft; `confirm` = Confirmed; `approved_hr_manager` = Approved; `customer_approved` = Customer Approved; `reject` = Rejected; `done` = Done; `cancel` = Cancelled | construction_contracting_change_order:46 | - |
| Number | `name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | construction_contracting_change_order:57 | - |
| Create Date | `date` | Datetime | Tùy chỉnh Xboss | True | - | fields.Datetime.now() | - | - | construction_contracting_change_order:60 | - |
| Customer | `partner_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.user.partner_id.id | - | res.partner | construction_contracting_change_order:65 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | True | True | lambda self: self.env.user.company_id | - | res.company | construction_contracting_change_order:71 | - |
| Project | `project_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | project.project | construction_contracting_change_order:77 | - |
| Job Order | `task_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task | construction_contracting_change_order:82 | - |
| Contract/Analytic Account | `analytic_account_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | account.analytic.account | construction_contracting_change_order:86 | - |
| Reason for Change | `reason_note` | Text | Tùy chỉnh Xboss | - | - | - | - | - | construction_contracting_change_order:91 | - |
| Change order line | `order_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | construction.change.order.line | construction_contracting_change_order:94 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | True | True | lambda self: self.env.user.company_id.currency_id | - | res.currency | construction_contracting_change_order:99 | - |
| Responsible User / Person | `user_id` | Many2one | Tùy chỉnh Xboss | True | True | lambda self: self.env.user.id | - | res.users | construction_contracting_change_order:105 | - |
| Total | `total` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_total` (lưu) | - | construction_contracting_change_order:111 | - |
| Note | `note` | Text | Tùy chỉnh Xboss | - | - | - | - | - | construction_contracting_change_order:116 | - |
| Terms and Conditions | `term` | Text | Tùy chỉnh Xboss | - | - | - | - | - | construction_contracting_change_order:119 | - |
| Approved By | `approve_by` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.users | construction_contracting_change_order:122 | - |
| Approved Date | `approve_date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | construction_contracting_change_order:128 | - |
| Customer Approved | `customer_approve` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.users | construction_contracting_change_order:133 | - |
| Customer Approved Date | `customer_approve_date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | construction_contracting_change_order:139 | - |
| Confirmed By | `confirm_by` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.users | construction_contracting_change_order:145 | - |
| Confirmed Date | `confirm_date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | construction_contracting_change_order:151 | - |
| Closed By | `done_by` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.users | construction_contracting_change_order:156 | - |
| Closed Date | `done_date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | construction_contracting_change_order:162 | - |
| Guarantor One | `guarantor_1` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | construction_contracting_change_order:167 | - |
| Guarantor Two | `guarantor_2` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | construction_contracting_change_order:171 | - |
| Original Contract Amount | `original_contract_amount` | Float | Tùy chỉnh Xboss | - | - | - | - | - | construction_contracting_change_order:175 | - |
| Total Contract Amount All Change | `total_contract_amount_all_change` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_newamount` (lưu) | - | construction_contracting_change_order:178 | - |
| Original Job Completion Date | `original_job_completion_date` | Date | Tùy chỉnh Xboss | - | - | fields.date.today() | - | - | construction_contracting_change_order:183 | - |
| New Estimation Completion Date | `new_estimation_completion_date` | Date | Tùy chỉnh Xboss | - | - | fields.date.today() | - | - | construction_contracting_change_order:188 | - |
| Is Sale order | `is_saleorder` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | construction_contracting_change_order:193 | - |
| Pricelist | `pricelist_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | product.pricelist | construction_contracting_change_order:197 | - |
| Untaxed Amount | `amount_untaxed` | Monetary | Tùy chỉnh Xboss | - | True | - | compute `_amount_all` (lưu) | - | construction_contracting_change_order:202 | - |
| Taxes | `amount_tax` | Monetary | Tùy chỉnh Xboss | - | True | - | compute `_amount_all` (lưu) | - | construction_contracting_change_order:208 | - |
| Amount Total | `amount_total` | Monetary | Tùy chỉnh Xboss | - | True | - | compute `_amount_all` (lưu) | - | construction_contracting_change_order:214 | - |
| Sales Quotation | `quotation_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | sale.order | construction_contracting_change_order:222 | - |
| Signature | `custom_signature` | Binary | Tùy chỉnh Xboss | - | True | - | - | - | construction_contracting_change_order_sign:14 | - |
| Sign On | `custom_signed_on` | Datetime | Tùy chỉnh Xboss | - | True | - | - | - | construction_contracting_change_order_sign:19 | - |
| Sign By | `custom_signed_by` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.partner | construction_contracting_change_order_sign:24 | - |
| Security Token | `access_token` | Char | Tùy chỉnh Xboss | - | - | _default_access_token | - | - | construction_contracting_change_order_sign:30 | - |
| Is Subcontractor Change Order | `is_custom_subcontractor` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | job_order_subcontracting_extend:8 | - |
| Subcontractor | `custom_subcontractor_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | job_order_subcontracting_extend:12 | - |
| Main Customer Contract Link | `custom_customer_contract_id` | Many2one | Tùy chỉnh Xboss | - | False | - | - | sale.order | sale_customer_contract_extend:9 | - |
| Appendix Version | `appendix_version` | Char | Tùy chỉnh Xboss | - | True | V1 | - | - | sale_customer_contract_extend:15 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `access_token` | field_default | _default_access_token | construction_contracting_change_order_sign |
| `amount_tax` | compute | ['order_line_ids.price_total'] | construction_contracting_change_order |
| `amount_total` | compute | ['order_line_ids.price_total'] | construction_contracting_change_order |
| `amount_untaxed` | compute | ['order_line_ids.price_total'] | construction_contracting_change_order |
| `analytic_account_id` | onchange | ['project_id'] | construction_contracting_change_order _onchange_project |
| `appendix_version` | field_default | V1 | sale_customer_contract_extend |
| `company_id` | field_default | lambda self: self.env.user.company_id | construction_contracting_change_order |
| `currency_id` | field_default | lambda self: self.env.user.company_id.currency_id | construction_contracting_change_order |
| `date` | field_default | fields.Datetime.now() | construction_contracting_change_order |
| `is_saleorder` | field_default | - | construction_contracting_change_order |
| `name` | create_override | - | construction_contracting_change_order |
| `new_estimation_completion_date` | field_default | fields.date.today() | construction_contracting_change_order |
| `original_job_completion_date` | field_default | fields.date.today() | construction_contracting_change_order |
| `partner_id` | field_default | lambda self: self.env.user.partner_id.id | construction_contracting_change_order |
| `partner_id` | onchange | ['project_id'] | construction_contracting_change_order _onchange_project |
| `pricelist_id` | onchange | ['partner_id'] | construction_contracting_change_order _onchange_partner |
| `state` | field_default | draft | construction_contracting_change_order |
| `total` | compute | ['order_line_ids'] | construction_contracting_change_order |
| `total_contract_amount_all_change` | compute | ['original_contract_amount', 'amount_total'] | construction_contracting_change_order |
| `user_id` | field_default | lambda self: self.env.user.id | construction_contracting_change_order |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_project` | project_id | analytic_account_id, partner_id | construction_contracting_change_order/models/construction_change_order.py:238 |
| `_onchange_partner` | partner_id | pricelist_id | construction_contracting_change_order/models/construction_change_order.py:244 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `total` | `_compute_total` | Có | order_line_ids | construction_contracting_change_order/models/construction_change_order.py:16 |
| `total_contract_amount_all_change` | `_compute_newamount` | Có | original_contract_amount, amount_total | construction_contracting_change_order/models/construction_change_order.py:24 |
| `amount_untaxed` | `_amount_all` | Có | order_line_ids.price_total | construction_contracting_change_order/models/construction_change_order.py:29 |
| `amount_tax` | `_amount_all` | Có | order_line_ids.price_total | construction_contracting_change_order/models/construction_change_order.py:29 |
| `amount_total` | `_amount_all` | Có | order_line_ids.price_total | construction_contracting_change_order/models/construction_change_order.py:29 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm | `confirm_state` | object | state != 'draft' | project.group_project_user | - | construction_contracting_change_order |
| Approve | `approve_state` | object | state != 'confirm' | project.group_project_manager | - | construction_contracting_change_order |
| Customer Approve | `customer_approve_state` | object | state != 'approved_hr_manager' | project.group_project_manager | - | construction_contracting_change_order |
| Done | `done_state` | object | state != 'customer_approved' | - | - | construction_contracting_change_order |
| Reject | `reject_state` | object | state not in ('confirm','approved_hr_manager') | project.group_project_manager | - | construction_contracting_change_order |
| Cancel | `cancel_state` | object | state != 'draft' | - | - | construction_contracting_change_order |
| Set To Draft | `draft_state` | object | state not in ('cancel','reject') | - | - | construction_contracting_change_order |
| Create Quotation | `create_saleorder` | object | state != 'done' or is_saleorder != False | project.group_project_manager | - | construction_contracting_change_order |
| Contracts | `show_contract` | object | - | - | - | construction_contracting_change_order |
| Sale Orders | `show_saleorder` | object | - | - | - | construction_contracting_change_order |
| Send by Email | `action_construction_change_send_by_email` | object | state not in ('approved_hr_manager','customer_approved','done') | - | - | construction_contracting_change_order_sign |
| - | `preview_change_order_custom` | object | state not in ('approved_hr_manager','customer_approved','done') | - | - | construction_contracting_change_order_sign |
| Create Customer Contract | `create_saleorder` | object | 1 | project.group_project_manager | - | sale_customer_contract_extend |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order | Tùy chỉnh Xboss | models/construction_change_order.py:230 | Có | 2/0 | name | tạo ? | - | - | - | số CT construction.change.order.seq |
| 2 | sale_customer_contract_extend | Tùy chỉnh Xboss | models/change_order.py:24 | Có | 0/2 | appendix_version, name | tạo ? | - | - | - | - |

### `_amount_all`
Decorator: `api.depends('order_line_ids.price_total')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order | Tùy chỉnh Xboss | models/construction_change_order.py:29 | Không | - | amount_tax, amount_total, amount_untaxed | - | - | - | - | - |

### `_compute_access_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order_sign | Tùy chỉnh Xboss | models/construction_change_order.py:35 | Có | 0/1 | - | - | - | - | - | - |

### `_compute_newamount`
Decorator: `api.depends('original_contract_amount', 'amount_total')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order | Tùy chỉnh Xboss | models/construction_change_order.py:24 | Không | - | total_contract_amount_all_change | - | - | - | - | - |

### `_compute_total`
Decorator: `api.depends('order_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order | Tùy chỉnh Xboss | models/construction_change_order.py:16 | Không | - | total | - | - | - | - | - |

### `_default_access_token`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order_sign | Tùy chỉnh Xboss | models/construction_change_order.py:11 | Không | - | - | - | - | - | - | - |

### `_find_mail_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order_sign | Tùy chỉnh Xboss | models/construction_change_order.py:48 | Không | - | - | - | - | - | - | - |

### `_onchange_partner`
Decorator: `api.onchange('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order | Tùy chỉnh Xboss | models/construction_change_order.py:244 | Không | - | pricelist_id | - | - | - | - | - |

### `_onchange_project`
Decorator: `api.onchange('project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order | Tùy chỉnh Xboss | models/construction_change_order.py:238 | Không | - | analytic_account_id, partner_id | - | - | - | - | - |

### `_prepare_quotation_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order | Tùy chỉnh Xboss | models/construction_change_order.py:324 | Không | - | - | tạo ? | - | - | - | - |

### `action_construction_change_send_by_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order_sign | Tùy chỉnh Xboss | models/construction_change_order.py:57 | Không | - | - | - | - | - | - | mở mail.compose.message; gọi _find_mail_template |

### `approve_state`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order | Tùy chỉnh Xboss | models/construction_change_order.py:258 | Không | - | approve_by, approve_date, state | - | - | - | - | - |

### `cancel_state`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order | Tùy chỉnh Xboss | models/construction_change_order.py:279 | Không | - | state | - | - | - | - | - |

### `confirm_state`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order | Tùy chỉnh Xboss | models/construction_change_order.py:249 | Không | - | confirm_by, confirm_date, state | - | - | - | You can not confirm change order without line. | - |

### `create_saleorder`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order | Tùy chỉnh Xboss | models/construction_change_order.py:343 | Không | - | is_saleorder, quotation_id | tạo ? | - | - | - | gọi _prepare_quotation_line |

### `customer_approve_state`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order | Tùy chỉnh Xboss | models/construction_change_order.py:265 | Không | - | customer_approve, customer_approve_date, state | - | - | - | - | - |

### `done_state`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order | Tùy chỉnh Xboss | models/construction_change_order.py:272 | Không | - | done_by, done_date, state | - | - | - | - | - |

### `draft_state`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order | Tùy chỉnh Xboss | models/construction_change_order.py:284 | Không | - | state | - | - | - | - | - |

### `preview_change_order_custom`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order_sign | Tùy chỉnh Xboss | models/construction_change_order.py:40 | Không | - | - | - | - | - | - | mở ir.actions.act_url |

### `reject_state`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order | Tùy chỉnh Xboss | models/construction_change_order.py:289 | Không | - | state | - | - | - | - | - |

### `show_contract`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order | Tùy chỉnh Xboss | models/construction_change_order.py:301 | Không | - | domain | - | - | - | - | - |

### `show_saleorder`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order | Tùy chỉnh Xboss | models/construction_change_order.py:317 | Không | - | - | - | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_change_order | Tùy chỉnh Xboss | models/construction_change_order.py:294 | Có | 1/0 | - | - | - | - | You can not delete change order. | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_customer_contract_extend | Tùy chỉnh Xboss | models/change_order.py:36 | Có | 0/2 | appendix_version, name | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_construction_contract_change_order | Change Orders | tree,form | - | - | construction_contracting_change_order |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_construction_contract_change_order_child | Change Orders | menu_construction_contract_change_order | - | construction_contracting_change_order |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| construction_contract_change_report | Print Change Order | qweb-pdf | construction_contracting_change_order.change_order_print | - | construction_contracting_change_order |

## Cron

không có

## Hành động tự động

không có

## Server action

không có

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| email_template_construction_change_order_custom | Construction Change Order : Send by email | {{ object.company_id.name }}(Ref {{ object.name or 'n/a' }}) - Signature Request | - | - | construction_contracting_change_order_sign |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| contracting_change_order_multi_comp_rule | Contracting Change Order multi-company | ['\|', ('company_id', '=', False), ('company_id', 'in', company_ids)] | - | - | construction_contracting_change_order |
| construction_change_order_portal_rule_custom | Portal Personal Change Orders Portal | [('partner_id','child_of',[user.commercial_partner_id.id])] | ['base.group_portal'] | {'read': 'True', 'write': 'True', 'create': 'False', 'unlink': 'True'} | construction_contracting_change_order_sign |
| construction_change_order_subcontractor_portal_rule_custom | Subcontractor - Portal Personal Change Orders Portal | ['\|',('partner_id','child_of',[user.commercial_partner_id.id]),('custom_subcontractor_id','child_of',[user.commercial_partner_id.id])] | ['base.group_portal'] | {'read': 'True', 'write': 'True', 'create': 'False', 'unlink': 'True'} | job_order_subcontracting_extend |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_portal` | Portal | - |
| `base.base.group_portal` | - | - |
| `project.base.group_portal` | - | group_project_milestone |
| `stock.base.group_portal` | - | stock.group_production_lot |
| `website.base.group_portal` | - | website.website_page_controller_expose |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sensitive_button_no_group | Trung bình | construction_contracting_change_order/views/construction_change_order_view.xml construction_change_order_form_view | Nút Done (done_state) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | construction_contracting_change_order/views/construction_change_order_view.xml construction_change_order_form_view | Nút Cancel (cancel_state) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | construction_contracting_change_order/views/construction_change_order_view.xml construction_change_order_form_view | Nút Set To Draft (draft_state) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | construction_contracting_change_order_sign/models/construction_change_order.py:30 | Trường access_token không có trên view nào đã quét |
| field_not_on_view | Thấp | sale_customer_contract_extend/models/change_order.py:15 | Trường appendix_version không có trên view nào đã quét |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Reject

- Điểm vào: Reject (hàm reject_state)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. construction_contracting_change_order (models/construction_change_order.py:289), Tùy chỉnh Xboss, không gọi super
- Trường được gán: state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Set To Draft

- Điểm vào: Set To Draft (hàm draft_state)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. construction_contracting_change_order (models/construction_change_order.py:284), Tùy chỉnh Xboss, không gọi super
- Trường được gán: state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Done

- Điểm vào: Done (hàm done_state)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. construction_contracting_change_order (models/construction_change_order.py:272), Tùy chỉnh Xboss, không gọi super
- Trường được gán: done_by; done_date; state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Customer Approve

- Điểm vào: Customer Approve (hàm customer_approve_state)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. construction_contracting_change_order (models/construction_change_order.py:265), Tùy chỉnh Xboss, không gọi super
- Trường được gán: customer_approve; customer_approve_date; state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Create Quotation

- Điểm vào: Create Quotation (hàm create_saleorder)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. construction_contracting_change_order (models/construction_change_order.py:343), Tùy chỉnh Xboss, không gọi super
- Trường được gán: is_saleorder; quotation_id
- Hàm phụ được gọi: _prepare_quotation_line
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Confirm

- Điểm vào: Confirm (hàm confirm_state)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. construction_contracting_change_order (models/construction_change_order.py:249), Tùy chỉnh Xboss, không gọi super
- Trường được gán: confirm_by; confirm_date; state
- Báo lỗi: You can not confirm change order without line.
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Cancel

- Điểm vào: Cancel (hàm cancel_state)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. construction_contracting_change_order (models/construction_change_order.py:279), Tùy chỉnh Xboss, không gọi super
- Trường được gán: state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Approve

- Điểm vào: Approve (hàm approve_state)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. construction_contracting_change_order (models/construction_change_order.py:258), Tùy chỉnh Xboss, không gọi super
- Trường được gán: approve_by; approve_date; state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
