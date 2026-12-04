# Hồ sơ kỹ thuật: `deliverable.payment.plan.line`

Mô tả: Deliverable Payment Plan Line  
Loại: model  
Thuộc tính: _description=Deliverable Payment Plan Line, _order=from_date

## Số liệu

- Trường: 28 (Xboss 28, chuẩn bị sửa 0)
- Hàm: 13 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 25, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| deliverable_payment_plan | Tùy chỉnh Xboss | define | models/payment_plan.py:301 |
| xb_cons_kpi_data | Tùy chỉnh Xboss | extend | models/deliverable_payment_plan_line.py:4 |
| hotfix_xb_website_cons_kpi_dashboard_04 | Tùy chỉnh Xboss | extend | models/deliverable_payment_plan_line.py:4 |
| hotfix_xb_website_cons_kpi_dashboard_06 | Tùy chỉnh Xboss | extend | models/deliverable_payment_plan_line.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_name` (lưu) | - | deliverable_payment_plan:306 | - |
| Plan | `plan_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | deliverable.payment.plan | deliverable_payment_plan:307 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `plan_id.currency_id` | res.currency | deliverable_payment_plan:308 | - |
| From Date | `from_date` | Date | Tùy chỉnh Xboss | True | - | - | - | - | deliverable_payment_plan:316 | - |
| To Date | `to_date` | Date | Tùy chỉnh Xboss | True | - | - | - | - | deliverable_payment_plan:317 | - |
| Investor Plan Amount | `investor_plan_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | deliverable_payment_plan:319 | - |
| Investor Plan Accumulated Amount | `investor_plan_accumulated_amount` | Monetary | Tùy chỉnh Xboss | - | True | - | compute `_compute_investor_plan_acc` (lưu) | - | deliverable_payment_plan:323 | - |
| Plan % | `plan_percentage` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_plan_percentage` (lưu) | - | deliverable_payment_plan:331 | - |
| Plan Amount | `plan_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_plan_amount` (lưu) | - | deliverable_payment_plan:338 | - |
| Plan % Accumulated | `plan_percentage_accumulated` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_plan_acc` (lưu) | - | deliverable_payment_plan:344 | - |
| Plan Accumulated Amount | `plan_accumulated_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_plan_acc` (lưu) | - | deliverable_payment_plan:347 | - |
| Plan IPC Amount | `plan_ipc_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | deliverable_payment_plan:350 | - |
| Plan Accumulated IPC Amount | `plan_accumulated_ipc_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_plan_acc` (lưu) | - | deliverable_payment_plan:351 | - |
| Actual Amount | `actual_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_actual_amount` (lưu) | - | deliverable_payment_plan:355 | - |
| Actual % | `actual_percentage` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_actual_amount` (lưu) | - | deliverable_payment_plan:360 | - |
| Actual Accumulated Amount | `actual_accumulated_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_actual_amount` (lưu) | - | deliverable_payment_plan:364 | - |
| Actual % Accumulated | `actual_percentage_accumulated` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_actual_amount` (lưu) | - | deliverable_payment_plan:368 | - |
| Actual IPC Amount | `actual_ipc_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_actual_ipc_amount` (lưu) | - | deliverable_payment_plan:373 | - |
| Actual Accumulated IPC Amount | `actual_accumulated_ipc_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_actual_accumulated_ipc_amount` (lưu) | - | deliverable_payment_plan:377 | - |
| Actual Paid Amount | `actual_paid_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_actual_paid_amount` (lưu) | - | deliverable_payment_plan:382 | - |
| Actual Accumulated Paid Amount | `actual_accumulated_paid_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_actual_accumulated_paid_amount` (lưu) | - | deliverable_payment_plan:386 | - |
| Plan Cash In Amount | `plan_cash_in_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_cons_kpi_data:12 | - |
| Plan Cash Out Amount | `plan_cash_out_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_cons_kpi_data:15 | - |
| Plan Accumulated Cash In Amount | `plan_accumulated_cash_in_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_plan_cash_accumulated` (lưu) | - | xb_cons_kpi_data:18 | - |
| Plan Accumulated Cash Out Amount | `plan_accumulated_cash_out_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_plan_cash_accumulated` (lưu) | - | xb_cons_kpi_data:22 | - |
| Cost Conversion Rate | `cost_conversion_rate` | Float | Tùy chỉnh Xboss | - | - | - | - | - | hotfix_xb_website_cons_kpi_dashboard_04:7 | - |
| Plan Cost | `plan_cost_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | hotfix_xb_website_cons_kpi_dashboard_06:7 | - |
| Accumulated Cost | `plan_accumulated_cost_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_plan_accumulated_cost` (lưu) | - | hotfix_xb_website_cons_kpi_dashboard_06:10 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `actual_accumulated_amount` | compute | ['plan_id.type', 'plan_id.customer_contract_id.order_line.complete_qty', 'plan_id.subcontractor_contract_id.order_line.complete_qty', 'plan_id.customer_contract_id.order_line.qty_delivered', 'plan_id. | deliverable_payment_plan |
| `actual_accumulated_ipc_amount` | compute | ['plan_id', 'plan_id.line_ids.from_date', 'plan_id.line_ids.actual_ipc_amount'] | deliverable_payment_plan |
| `actual_accumulated_paid_amount` | compute | ['plan_id', 'plan_id.line_ids.from_date', 'plan_id.line_ids.actual_paid_amount'] | deliverable_payment_plan |
| `actual_amount` | compute | ['plan_id.type', 'plan_id.customer_contract_id.order_line.complete_qty', 'plan_id.subcontractor_contract_id.order_line.complete_qty', 'plan_id.customer_contract_id.order_line.qty_delivered', 'plan_id. | deliverable_payment_plan |
| `actual_ipc_amount` | compute | ['plan_id.customer_contract_id.ipc_ids.total_amount', 'plan_id.customer_contract_id.ipc_ids.custom_status', 'plan_id.customer_contract_id.ipc_ids.date', 'plan_id.subcontractor_contract_id.ipc_ids.tota | deliverable_payment_plan |
| `actual_paid_amount` | compute | ['plan_id.customer_contract_id.invoice_ids.amount_residual', 'plan_id.customer_contract_id.invoice_ids.state', 'plan_id.subcontractor_contract_id.invoice_ids.amount_residual', 'plan_id.subcontractor_c | deliverable_payment_plan |
| `actual_percentage` | compute | ['plan_id.type', 'plan_id.customer_contract_id.order_line.complete_qty', 'plan_id.subcontractor_contract_id.order_line.complete_qty', 'plan_id.customer_contract_id.order_line.qty_delivered', 'plan_id. | deliverable_payment_plan |
| `actual_percentage_accumulated` | compute | ['plan_id.type', 'plan_id.customer_contract_id.order_line.complete_qty', 'plan_id.subcontractor_contract_id.order_line.complete_qty', 'plan_id.customer_contract_id.order_line.qty_delivered', 'plan_id. | deliverable_payment_plan |
| `currency_id` | related | plan_id.currency_id | - |
| `investor_plan_accumulated_amount` | compute | ['investor_plan_amount', 'from_date', 'plan_id.line_ids', 'plan_id.line_ids.investor_plan_amount', 'plan_id.line_ids.from_date'] | deliverable_payment_plan |
| `name` | compute | ['from_date', 'plan_id.s_curve_mode', 'plan_id.date_week_start', 'plan_id.line_ids.from_date'] | deliverable_payment_plan |
| `plan_accumulated_amount` | compute | ['plan_amount', 'plan_percentage', 'plan_ipc_amount', 'from_date', 'plan_id.line_ids', 'plan_id.line_ids.plan_amount', 'plan_id.line_ids.plan_percentage', 'plan_id.line_ids.plan_ipc_amount', 'plan_id. | deliverable_payment_plan |
| `plan_accumulated_cash_in_amount` | compute | ['plan_cash_in_amount', 'plan_cash_out_amount', 'from_date', 'plan_id.line_ids.plan_cash_in_amount', 'plan_id.line_ids.plan_cash_out_amount', 'plan_id.line_ids.from_date'] | xb_cons_kpi_data |
| `plan_accumulated_cash_out_amount` | compute | ['plan_cash_in_amount', 'plan_cash_out_amount', 'from_date', 'plan_id.line_ids.plan_cash_in_amount', 'plan_id.line_ids.plan_cash_out_amount', 'plan_id.line_ids.from_date'] | xb_cons_kpi_data |
| `plan_accumulated_cost_amount` | compute | ['plan_cost_amount', 'from_date', 'plan_id.line_ids.plan_cost_amount', 'plan_id.line_ids.from_date'] | hotfix_xb_website_cons_kpi_dashboard_06 |
| `plan_accumulated_ipc_amount` | compute | ['plan_amount', 'plan_percentage', 'plan_ipc_amount', 'from_date', 'plan_id.line_ids', 'plan_id.line_ids.plan_amount', 'plan_id.line_ids.plan_percentage', 'plan_id.line_ids.plan_ipc_amount', 'plan_id. | deliverable_payment_plan |
| `plan_percentage` | compute | ['plan_amount', 'plan_id.total_project_amount'] | deliverable_payment_plan |
| `plan_percentage_accumulated` | compute | ['plan_amount', 'plan_percentage', 'plan_ipc_amount', 'from_date', 'plan_id.line_ids', 'plan_id.line_ids.plan_amount', 'plan_id.line_ids.plan_percentage', 'plan_id.line_ids.plan_ipc_amount', 'plan_id. | deliverable_payment_plan |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_name` | Có | from_date, plan_id.s_curve_mode, plan_id.date_week_start, plan_id.line_ids.from_date | deliverable_payment_plan/models/payment_plan.py:494 |
| `investor_plan_accumulated_amount` | `_compute_investor_plan_acc` | Có | investor_plan_amount, from_date, plan_id.line_ids, plan_id.line_ids.investor_plan_amount, plan_id.line_ids.from_date | deliverable_payment_plan/models/payment_plan.py:397 |
| `plan_percentage` | `_compute_plan_percentage` | Có | plan_amount, plan_id.total_project_amount | deliverable_payment_plan/models/payment_plan.py:422 |
| `plan_percentage_accumulated` | `_compute_plan_acc` | Có | plan_amount, plan_percentage, plan_ipc_amount, from_date, plan_id.line_ids, plan_id.line_ids.plan_amount, plan_id.line_ids.plan_percentage, plan_id.line_ids.plan_ipc_amount, plan_id.line_ids.from_date | deliverable_payment_plan/models/payment_plan.py:450 |
| `plan_accumulated_amount` | `_compute_plan_acc` | Có | plan_amount, plan_percentage, plan_ipc_amount, from_date, plan_id.line_ids, plan_id.line_ids.plan_amount, plan_id.line_ids.plan_percentage, plan_id.line_ids.plan_ipc_amount, plan_id.line_ids.from_date | deliverable_payment_plan/models/payment_plan.py:450 |
| `plan_accumulated_ipc_amount` | `_compute_plan_acc` | Có | plan_amount, plan_percentage, plan_ipc_amount, from_date, plan_id.line_ids, plan_id.line_ids.plan_amount, plan_id.line_ids.plan_percentage, plan_id.line_ids.plan_ipc_amount, plan_id.line_ids.from_date | deliverable_payment_plan/models/payment_plan.py:450 |
| `actual_amount` | `_compute_actual_amount` | Có | plan_id.type, plan_id.customer_contract_id.order_line.complete_qty, plan_id.subcontractor_contract_id.order_line.complete_qty, plan_id.customer_contract_id.order_line.qty_delivered, plan_id.subcontrac | deliverable_payment_plan/models/payment_plan.py:528 |
| `actual_percentage` | `_compute_actual_amount` | Có | plan_id.type, plan_id.customer_contract_id.order_line.complete_qty, plan_id.subcontractor_contract_id.order_line.complete_qty, plan_id.customer_contract_id.order_line.qty_delivered, plan_id.subcontrac | deliverable_payment_plan/models/payment_plan.py:528 |
| `actual_accumulated_amount` | `_compute_actual_amount` | Có | plan_id.type, plan_id.customer_contract_id.order_line.complete_qty, plan_id.subcontractor_contract_id.order_line.complete_qty, plan_id.customer_contract_id.order_line.qty_delivered, plan_id.subcontrac | deliverable_payment_plan/models/payment_plan.py:528 |
| `actual_percentage_accumulated` | `_compute_actual_amount` | Có | plan_id.type, plan_id.customer_contract_id.order_line.complete_qty, plan_id.subcontractor_contract_id.order_line.complete_qty, plan_id.customer_contract_id.order_line.qty_delivered, plan_id.subcontrac | deliverable_payment_plan/models/payment_plan.py:528 |
| `actual_ipc_amount` | `_compute_actual_ipc_amount` | Có | plan_id.customer_contract_id.ipc_ids.total_amount, plan_id.customer_contract_id.ipc_ids.custom_status, plan_id.customer_contract_id.ipc_ids.date, plan_id.subcontractor_contract_id.ipc_ids.total_amount | deliverable_payment_plan/models/payment_plan.py:597 |
| `actual_accumulated_ipc_amount` | `_compute_actual_accumulated_ipc_amount` | Có | plan_id, plan_id.line_ids.from_date, plan_id.line_ids.actual_ipc_amount | deliverable_payment_plan/models/payment_plan.py:626 |
| `actual_paid_amount` | `_compute_actual_paid_amount` | Có | plan_id.customer_contract_id.invoice_ids.amount_residual, plan_id.customer_contract_id.invoice_ids.state, plan_id.subcontractor_contract_id.invoice_ids.amount_residual, plan_id.subcontractor_contract_ | deliverable_payment_plan/models/payment_plan.py:650 |
| `actual_accumulated_paid_amount` | `_compute_actual_accumulated_paid_amount` | Có | plan_id, plan_id.line_ids.from_date, plan_id.line_ids.actual_paid_amount | deliverable_payment_plan/models/payment_plan.py:668 |
| `plan_accumulated_cash_in_amount` | `_compute_plan_cash_accumulated` | Có | plan_cash_in_amount, plan_cash_out_amount, from_date, plan_id.line_ids.plan_cash_in_amount, plan_id.line_ids.plan_cash_out_amount, plan_id.line_ids.from_date | xb_cons_kpi_data/models/deliverable_payment_plan_line.py:33 |
| `plan_accumulated_cash_out_amount` | `_compute_plan_cash_accumulated` | Có | plan_cash_in_amount, plan_cash_out_amount, from_date, plan_id.line_ids.plan_cash_in_amount, plan_id.line_ids.plan_cash_out_amount, plan_id.line_ids.from_date | xb_cons_kpi_data/models/deliverable_payment_plan_line.py:33 |
| `plan_accumulated_cost_amount` | `_compute_plan_accumulated_cost` | Có | plan_cost_amount, from_date, plan_id.line_ids.plan_cost_amount, plan_id.line_ids.from_date | hotfix_xb_website_cons_kpi_dashboard_06/models/deliverable_payment_plan_line.py:16 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_actual_accumulated_ipc_amount`
Decorator: `api.depends('plan_id', 'plan_id.line_ids.from_date', 'plan_id.line_ids.actual_ipc_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deliverable_payment_plan | Tùy chỉnh Xboss | models/payment_plan.py:626 | Không | - | actual_accumulated_ipc_amount | - | - | - | - | - |

### `_compute_actual_accumulated_paid_amount`
Decorator: `api.depends('plan_id', 'plan_id.line_ids.from_date', 'plan_id.line_ids.actual_paid_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deliverable_payment_plan | Tùy chỉnh Xboss | models/payment_plan.py:668 | Không | - | actual_accumulated_paid_amount | - | - | - | - | - |

### `_compute_actual_amount`
Decorator: `api.depends('plan_id.type', 'plan_id.customer_contract_id.order_line.complete_qty', 'plan_id.subcontractor_contract_id.order_line.complete_qty', 'plan_id.customer_contract_id.order_line.qty_delivered', 'plan_id.subcontractor_contract_id.order_line.qty_received', 'from_date', 'to_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deliverable_payment_plan | Tùy chỉnh Xboss | models/payment_plan.py:528 | Không | - | actual_accumulated_amount, actual_amount, actual_percentage, actual_percentage_accumulated | - | - | - | - | - |

### `_compute_actual_ipc_amount`
Decorator: `api.depends('plan_id.customer_contract_id.ipc_ids.total_amount', 'plan_id.customer_contract_id.ipc_ids.custom_status', 'plan_id.customer_contract_id.ipc_ids.date', 'plan_id.subcontractor_contract_id.ipc_ids.total_amount', 'plan_id.subcontractor_contract_id.ipc_ids.custom_status', 'plan_id.subcontractor_contract_id.ipc_ids.date', 'from_date', 'to_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deliverable_payment_plan | Tùy chỉnh Xboss | models/payment_plan.py:597 | Không | - | actual_ipc_amount | - | - | - | - | - |

### `_compute_actual_paid_amount`
Decorator: `api.depends('plan_id.customer_contract_id.invoice_ids.amount_residual', 'plan_id.customer_contract_id.invoice_ids.state', 'plan_id.subcontractor_contract_id.invoice_ids.amount_residual', 'plan_id.subcontractor_contract_id.invoice_ids.state', 'from_date', 'to_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deliverable_payment_plan | Tùy chỉnh Xboss | models/payment_plan.py:650 | Không | - | actual_paid_amount | - | - | - | - | - |

### `_compute_investor_plan_acc`
Decorator: `api.depends('investor_plan_amount', 'from_date', 'plan_id.line_ids', 'plan_id.line_ids.investor_plan_amount', 'plan_id.line_ids.from_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deliverable_payment_plan | Tùy chỉnh Xboss | models/payment_plan.py:397 | Không | - | investor_plan_accumulated_amount | - | - | - | - | - |

### `_compute_name`
Decorator: `api.depends('from_date', 'plan_id.s_curve_mode', 'plan_id.date_week_start', 'plan_id.line_ids.from_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deliverable_payment_plan | Tùy chỉnh Xboss | models/payment_plan.py:494 | Không | - | name | - | - | - | - | - |

### `_compute_plan_acc`
Decorator: `api.depends('plan_amount', 'plan_percentage', 'plan_ipc_amount', 'from_date', 'plan_id.line_ids', 'plan_id.line_ids.plan_amount', 'plan_id.line_ids.plan_percentage', 'plan_id.line_ids.plan_ipc_amount', 'plan_id.line_ids.from_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deliverable_payment_plan | Tùy chỉnh Xboss | models/payment_plan.py:450 | Không | - | plan_accumulated_amount, plan_accumulated_ipc_amount, plan_percentage_accumulated | - | - | - | - | - |

### `_compute_plan_accumulated_cost`
Decorator: `api.depends('plan_cost_amount', 'from_date', 'plan_id.line_ids.plan_cost_amount', 'plan_id.line_ids.from_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_xb_website_cons_kpi_dashboard_06 | Tùy chỉnh Xboss | models/deliverable_payment_plan_line.py:16 | Không | - | plan_accumulated_cost_amount | - | - | - | - | - |

### `_compute_plan_cash_accumulated`
Decorator: `api.depends('plan_cash_in_amount', 'plan_cash_out_amount', 'from_date', 'plan_id.line_ids.plan_cash_in_amount', 'plan_id.line_ids.plan_cash_out_amount', 'plan_id.line_ids.from_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_cons_kpi_data | Tùy chỉnh Xboss | models/deliverable_payment_plan_line.py:33 | Không | - | plan_accumulated_cash_in_amount, plan_accumulated_cash_out_amount | - | - | - | - | - |

### `_compute_plan_percentage`
Decorator: `api.depends('plan_amount', 'plan_id.total_project_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deliverable_payment_plan | Tùy chỉnh Xboss | models/payment_plan.py:422 | Không | - | plan_percentage | - | - | - | - | - |

### `_inverse_plan_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deliverable_payment_plan | Tùy chỉnh Xboss | models/payment_plan.py:436 | Không | - | plan_percentage | - | - | - | - | - |

### `_inverse_plan_percentage`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deliverable_payment_plan | Tùy chỉnh Xboss | models/payment_plan.py:430 | Không | - | plan_amount | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_payment_plan_line | Payment Plan Line | graph | - | - | deliverable_payment_plan |

## Menu

không có

## Báo cáo in

không có

## Cron

không có

## Hành động tự động

không có

## Server action

không có

## Mẫu email

không có

## Record rule

không có

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `project.group_project_user` | RWCD | deliverable_payment_plan |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `project.group_project_user` | User | base.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | deliverable_payment_plan/models/payment_plan.py:306 | Trường name không có trên view nào đã quét |
| field_not_on_view | Thấp | deliverable_payment_plan/models/payment_plan.py:308 | Trường currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | deliverable_payment_plan/models/payment_plan.py:317 | Trường to_date không có trên view nào đã quét |
| field_not_on_view | Thấp | deliverable_payment_plan/models/payment_plan.py:319 | Trường investor_plan_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | deliverable_payment_plan/models/payment_plan.py:323 | Trường investor_plan_accumulated_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | deliverable_payment_plan/models/payment_plan.py:331 | Trường plan_percentage không có trên view nào đã quét |
| field_not_on_view | Thấp | deliverable_payment_plan/models/payment_plan.py:338 | Trường plan_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | deliverable_payment_plan/models/payment_plan.py:344 | Trường plan_percentage_accumulated không có trên view nào đã quét |
| field_not_on_view | Thấp | deliverable_payment_plan/models/payment_plan.py:350 | Trường plan_ipc_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | deliverable_payment_plan/models/payment_plan.py:351 | Trường plan_accumulated_ipc_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | deliverable_payment_plan/models/payment_plan.py:355 | Trường actual_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | deliverable_payment_plan/models/payment_plan.py:360 | Trường actual_percentage không có trên view nào đã quét |
| field_not_on_view | Thấp | deliverable_payment_plan/models/payment_plan.py:364 | Trường actual_accumulated_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | deliverable_payment_plan/models/payment_plan.py:368 | Trường actual_percentage_accumulated không có trên view nào đã quét |
| field_not_on_view | Thấp | deliverable_payment_plan/models/payment_plan.py:373 | Trường actual_ipc_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | deliverable_payment_plan/models/payment_plan.py:377 | Trường actual_accumulated_ipc_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | deliverable_payment_plan/models/payment_plan.py:382 | Trường actual_paid_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | deliverable_payment_plan/models/payment_plan.py:386 | Trường actual_accumulated_paid_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_cons_kpi_data/models/deliverable_payment_plan_line.py:12 | Trường plan_cash_in_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_cons_kpi_data/models/deliverable_payment_plan_line.py:15 | Trường plan_cash_out_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_cons_kpi_data/models/deliverable_payment_plan_line.py:18 | Trường plan_accumulated_cash_in_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_cons_kpi_data/models/deliverable_payment_plan_line.py:22 | Trường plan_accumulated_cash_out_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_xb_website_cons_kpi_dashboard_04/models/deliverable_payment_plan_line.py:7 | Trường cost_conversion_rate không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_xb_website_cons_kpi_dashboard_06/models/deliverable_payment_plan_line.py:7 | Trường plan_cost_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_xb_website_cons_kpi_dashboard_06/models/deliverable_payment_plan_line.py:10 | Trường plan_accumulated_cost_amount không có trên view nào đã quét |
