# Hồ sơ kỹ thuật: `purchase.requisition`

Mô tả: Purchase Requisition  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Purchase Requisition, _order=id desc

## Số liệu

- Trường: 37 (Xboss 19, chuẩn bị sửa 0)
- Hàm: 23 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 14 (Xboss 6); báo cáo 1; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 6, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| purchase_requisition | Chuẩn Odoo | define | models/purchase_requisition.py:41 |
| xb_purchase_requisition | Tùy chỉnh Xboss | extend | models/purchase_requisition.py:7 |
| xb_purchase_requisition_request | Tùy chỉnh Xboss | extend | models/purchase_requisition.py:4 |
| xb_job_costing_management | Tùy chỉnh Xboss | extend | models/purchase_requisition.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Reference | `name` | Char | Chuẩn Odoo | True | True | New | - | - | purchase_requisition:50 | - |
| Source Document | `origin` | Char | Chuẩn Odoo | - | - | - | - | - | purchase_requisition:51 | - |
| Number of Orders | `order_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_orders_number` | - | purchase_requisition:52 | - |
| Vendor | `vendor_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.partner | purchase_requisition:53 | - |
| Agreement Type | `type_id` | Many2one | Chuẩn Odoo | True | - | _get_type_id | - | purchase.requisition.type | purchase_requisition:54 | - |
| Ordering Date | `ordering_date` | Date | Chuẩn Odoo | - | - | - | - | - | purchase_requisition:55 | - |
| Agreement Deadline | `date_end` | Datetime | Chuẩn Odoo | - | - | - | - | - | purchase_requisition:56 | - |
| Delivery Date | `schedule_date` | Date | Chuẩn Odoo | - | - | - | - | - | purchase_requisition:57 | - |
| Purchase Representative | `user_id` | Many2one | Chuẩn Odoo | - | - | lambda self: self.env.user | - | res.users | purchase_requisition:58 | - |
| - | `description` | Html | Chuẩn Odoo | - | - | - | - | - | purchase_requisition:61 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | True | - | lambda self: self.env.company | - | res.company | purchase_requisition:62 | - |
| Purchase Orders | `purchase_ids` | One2many | Chuẩn Odoo | - | - | - | - | purchase.order | purchase_requisition:63 | - |
| Products to Purchase | `line_ids` | One2many | Chuẩn Odoo | - | - | - | - | purchase.requisition.line | purchase_requisition:64 | - |
| Product | `product_id` | Many2one | Chuẩn Odoo | - | - | - | related `line_ids.product_id` | product.product | purchase_requisition:65 | - |
| Status | `state` | Selection | Chuẩn Odoo | True | - | draft | - | `PURCHASE_REQUISITION_STATES` | purchase_requisition:66 | - |
| - | `state_blanket_order` | Selection | Chuẩn Odoo | - | - | - | compute `_set_state` | `PURCHASE_REQUISITION_STATES` | purchase_requisition:69 | - |
| - | `is_quantity_copy` | Selection | Chuẩn Odoo | - | True | - | related `type_id.quantity_copy` | - | purchase_requisition:70 | - |
| Currency | `currency_id` | Many2one | Chuẩn Odoo | True | - | lambda self: self.env.company.currency_id.id | - | res.currency | purchase_requisition:71 | - |
| - | `is_required_journal` | Boolean | Tùy chỉnh Xboss | - | - | - | related `company_id.is_required_journal` | - | xb_purchase_requisition:10 | - |
| Billing Journal | `journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | xb_purchase_requisition:11 | - |
| - | `exclusive` | Selection | Tùy chỉnh Xboss | - | - | - | related `type_id.exclusive` | - | xb_purchase_requisition:16 | - |
| - | `is_create_bill` | Boolean | Tùy chỉnh Xboss | - | - | - | related `type_id.is_create_bill` | - | xb_purchase_requisition:17 | - |
| - | `is_create_adv_payment` | Boolean | Tùy chỉnh Xboss | - | - | - | related `type_id.is_create_adv_payment` | - | xb_purchase_requisition:18 | - |
| Journal Entry | `move_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.move | xb_purchase_requisition:19 | - |
| - | `move_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_move_count` | - | xb_purchase_requisition:20 | - |
| - | `payment_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_payment_count` | - | xb_purchase_requisition:21 | - |
| Payments | `payment_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.payment | xb_purchase_requisition:22 | - |
| Untaxed Amount | `amount_untaxed` | Monetary | Tùy chỉnh Xboss | - | True | - | compute `_compute_amount_all` (lưu) | - | xb_purchase_requisition:23 | - |
| Total | `amount_total` | Monetary | Tùy chỉnh Xboss | - | True | - | compute `_compute_amount_all` (lưu) | - | xb_purchase_requisition:24 | - |
| Residual amount | `adv_amount_residual` | Float | Tùy chỉnh Xboss | - | True | - | compute `_compute_adv_amount_residual` (lưu) | - | xb_purchase_requisition:25 | - |
| Project | `project_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.project | xb_purchase_requisition:26 | - |
| Contract Number | `contract_number` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_purchase_requisition:27 | - |
| Payment Terms | `payment_term_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.payment.term | xb_purchase_requisition:28 | - |
| Request Count | `workflow_request_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_workflow_request_count` | - | xb_purchase_requisition_request:7 | - |
| Expenses | `hr_expense_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.expense | xb_purchase_requisition_request:8 | - |
| Job Order / Subcontractor Job | `task_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task | xb_job_costing_management:9 | - |
| Operation Type | `picking_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.picking.type | xb_job_costing_management:13 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `adv_amount_residual` | compute | ['payment_ids.amount', 'amount_total', 'payment_ids.state'] | xb_purchase_requisition |
| `amount_total` | compute | ['line_ids.price_total'] | xb_purchase_requisition |
| `amount_untaxed` | compute | ['line_ids.price_total'] | xb_purchase_requisition |
| `company_id` | field_default | lambda self: self.env.company | purchase_requisition |
| `currency_id` | field_default | lambda self: self.env.company.currency_id.id | purchase_requisition |
| `currency_id` | button_context | currency_id | purchase_requisition %(action_purchase_requisition_to_so)d |
| `currency_id` | button_context | currency_id | purchase_requisition %(action_purchase_requisition_to_so)d |
| `currency_id` | button_context | currency_id | purchase_requisition %(action_purchase_requisition_list)d |
| `currency_id` | onchange | ['vendor_id'] | purchase_requisition _onchange_vendor |
| `exclusive` | related | type_id.exclusive | - |
| `is_create_adv_payment` | related | type_id.is_create_adv_payment | - |
| `is_create_bill` | related | type_id.is_create_bill | - |
| `is_quantity_copy` | related | type_id.quantity_copy | - |
| `is_required_journal` | related | company_id.is_required_journal | - |
| `move_count` | compute | - | xb_purchase_requisition |
| `name` | field_default | New | purchase_requisition |
| `order_count` | compute | ['purchase_ids'] | purchase_requisition |
| `payment_count` | compute | - | xb_purchase_requisition |
| `product_id` | related | line_ids.product_id | - |
| `state` | field_default | draft | purchase_requisition |
| `state_blanket_order` | compute | ['state'] | purchase_requisition |
| `type_id` | field_default | _get_type_id | purchase_requisition |
| `user_id` | field_default | lambda self: self.env.user | purchase_requisition |
| `user_id` | button_context | user_id | purchase_requisition %(action_purchase_requisition_to_so)d |
| `user_id` | button_context | user_id | purchase_requisition %(action_purchase_requisition_to_so)d |
| `workflow_request_count` | compute | ['hr_expense_ids'] | xb_purchase_requisition_request |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_vendor` | vendor_id | currency_id | purchase_requisition/models/purchase_requisition.py:80 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `order_count` | `_compute_orders_number` | Không | purchase_ids | purchase_requisition/models/purchase_requisition.py:103 |
| `state_blanket_order` | `_set_state` | Không | state | purchase_requisition/models/purchase_requisition.py:75 |
| `move_count` | `_compute_move_count` | Không | - | xb_purchase_requisition/models/purchase_requisition.py:61 |
| `payment_count` | `_compute_payment_count` | Không | - | xb_purchase_requisition/models/purchase_requisition.py:57 |
| `amount_untaxed` | `_compute_amount_all` | Có | line_ids.price_total | xb_purchase_requisition/models/purchase_requisition.py:41 |
| `amount_total` | `_compute_amount_all` | Có | line_ids.price_total | xb_purchase_requisition/models/purchase_requisition.py:41 |
| `adv_amount_residual` | `_compute_adv_amount_residual` | Có | payment_ids.amount, amount_total, payment_ids.state | xb_purchase_requisition/models/purchase_requisition.py:31 |
| `workflow_request_count` | `_compute_workflow_request_count` | Không | hr_expense_ids | xb_purchase_requisition_request/models/purchase_requisition.py:11 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_unlink_if_draft_or_cancel` | - | You can only delete draft or cancelled requisitions. | purchase_requisition/models/purchase_requisition.py:155 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| New Quotation | `%(action_purchase_requisition_to_so)d` | action | state != 'open' | - | - | purchase_requisition |
| New Quotation | `%(action_purchase_requisition_to_so)d` | action | state not in ('in_progress', 'ongoing') | - | - | purchase_requisition |
| Confirm | `action_in_progress` | object | state != 'draft' | - | - | purchase_requisition |
| Validate | `action_open` | object | state != 'in_progress' | - | - | purchase_requisition |
| Close | `action_done` | object | state not in ('open', 'ongoing') | - | - | purchase_requisition |
| Reset to Draft | `action_draft` | object | state != 'cancel' | - | - | purchase_requisition |
| Cancel | `action_cancel` | object | state not in ('draft', 'in_progress', 'ongoing') | - | - | purchase_requisition |
| - | `%(action_purchase_requisition_list)d` | action | state == 'draft' | - | - | purchase_requisition |
| Create Bill | `action_create_bill` | object | state != 'ongoing' or not is_create_bill | - | - | xb_purchase_requisition |
| Register Payment | `action_create_adv_payment` | object | state != 'ongoing' or not is_create_adv_payment | - | - | xb_purchase_requisition |
| - | `action_open_journal_entries` | object | move_count <= 0 | - | - | xb_purchase_requisition |
| - | `action_open_account_payments` | object | payment_count <= 0 | - | - | xb_purchase_requisition |
| Request Payment | `action_create_requisition_advance_payment_request` | object | state != 'ongoing' or not is_create_adv_payment | - | - | xb_purchase_requisition_request |
| - | `action_view_workflow_request` | object | workflow_request_count == 0 | - | - | xb_purchase_requisition_request |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_adv_amount_residual`
Decorator: `api.depends('payment_ids.amount', 'amount_total', 'payment_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition | Tùy chỉnh Xboss | models/purchase_requisition.py:31 | Không | - | adv_amount_residual | - | - | - | - | - |

### `_compute_amount_all`
Decorator: `api.depends('line_ids.price_total')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition | Tùy chỉnh Xboss | models/purchase_requisition.py:41 | Không | - | amount_total, amount_untaxed | - | - | - | - | - |

### `_compute_move_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition | Tùy chỉnh Xboss | models/purchase_requisition.py:61 | Không | - | move_count | - | - | - | - | - |

### `_compute_orders_number`
Decorator: `api.depends('purchase_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase_requisition.py:103 | Không | - | order_count | - | - | - | - | - |

### `_compute_payment_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition | Tùy chỉnh Xboss | models/purchase_requisition.py:57 | Không | - | payment_count | - | - | - | - | - |

### `_compute_workflow_request_count`
Decorator: `api.depends('hr_expense_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition_request | Tùy chỉnh Xboss | models/purchase_requisition.py:11 | Không | - | workflow_request_count | - | - | - | - | - |

### `_get_type_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase_requisition.py:47 | Không | - | - | - | - | - | - | - |

### `_onchange_vendor`
Decorator: `api.onchange('vendor_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase_requisition.py:80 | Không | - | currency_id | - | - | - | - | - |

### `_prepare_account_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition | Tùy chỉnh Xboss | models/purchase_requisition.py:65 | Không | - | - | - | - | - | Please select a journal for blanket orders or configure in the company settings. | - |

### `_set_state`
Decorator: `api.depends('state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase_requisition.py:75 | Không | - | state_blanket_order | - | - | - | - | - |

### `_unlink_if_draft_or_cancel`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase_requisition.py:155 | Không | - | - | - | - | - | You can only delete draft or cancelled requisitions. | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase_requisition.py:107 | Không | - | state | - | - | 1 | - | message_post |

### `action_create_adv_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition | Tùy chỉnh Xboss | models/purchase_requisition.py:117 | Không | - | - | - | - | - | - | - |

### `action_create_bill`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition | Tùy chỉnh Xboss | models/purchase_requisition.py:83 | Không | - | - | tạo account.move | - | - | - | gọi _prepare_account_move,action_open_journal_entries |

### `action_create_requisition_advance_payment_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition_request | Tùy chỉnh Xboss | models/purchase_requisition.py:16 | Không | - | - | - | - | - | - | - |

### `action_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase_requisition.py:142 | Không | - | state | - | - | 1 | To close this purchase requisition, cancel related Requests for Quotation.  Imagine the mess if someone confirms these duplicates: double the order, double the trouble :) | - |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase_requisition.py:138 | Không | - | state | - | - | - | - | - |

### `action_in_progress`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase_requisition.py:117 | Không | - | name, state | - | - | - | You cannot confirm agreement '%s' because there is no product line.; You cannot confirm the blanket order without price.; You cannot confirm the blanket order without quantity. | số CT purchase.requisition.blanket.order |

### `action_open`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase_requisition.py:135 | Không | - | state | - | - | - | - | - |

### `action_open_account_payments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition | Tùy chỉnh Xboss | models/purchase_requisition.py:105 | Không | - | create, delete | - | - | - | - | - |

### `action_open_journal_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition | Tùy chỉnh Xboss | models/purchase_requisition.py:88 | Không | - | create, delete | - | - | - | - | ref account.view_move_form |

### `action_view_workflow_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition_request | Tùy chỉnh Xboss | models/purchase_requisition.py:31 | Không | - | - | - | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase_requisition.py:159 | Có | 1/0 | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_purchase_requisition | Blanket Orders | tree,kanban,form | - | {} | purchase_requisition |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_purchase_requisition_pro_mgt | - | purchase.menu_procurement_management | - | purchase_requisition |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_report_purchase_requisitions | Purchase Agreements | qweb-pdf | purchase_requisition.report_purchaserequisitions | - | purchase_requisition |

## Cron

không có

## Hành động tự động

không có

## Server action

không có

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| purchase_requisition_comp_rule | Purchase Requisition multi-company | [('company_id', 'in', company_ids)] | - | - | purchase_requisition |

## Số chứng từ

| Mã | Tên | Tiền tố | Số chữ số | Theo kỳ | Module |
|---|---|---|---|---|---|
| purchase.requisition.blanket.order | Blanket Order | BO | 5 | - | purchase_requisition |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `purchase.group_purchase_user` | RWCD | purchase_requisition |
| `purchase.group_purchase_manager` | R--- | purchase_requisition |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `purchase.group_purchase_user` | User | base.group_user |
| `purchase.group_purchase_manager` | Administrator | group_purchase_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| env_ref | Trung bình | xb_purchase_requisition/models/purchase_requisition.py:88 action_open_journal_entries | Tham chiếu cứng: account.view_move_form |
| field_not_on_view | Thấp | xb_purchase_requisition/models/purchase_requisition.py:19 | Trường move_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_requisition/models/purchase_requisition.py:22 | Trường payment_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_requisition/models/purchase_requisition.py:23 | Trường amount_untaxed không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_requisition/models/purchase_requisition.py:24 | Trường amount_total không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_requisition/models/purchase_requisition.py:25 | Trường adv_amount_residual không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_requisition_request/models/purchase_requisition.py:8 | Trường hr_expense_ids không có trên view nào đã quét |
