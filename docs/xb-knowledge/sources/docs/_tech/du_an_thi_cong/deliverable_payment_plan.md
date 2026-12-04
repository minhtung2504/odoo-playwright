# Hồ sơ kỹ thuật: `deliverable.payment.plan`

Loại: model  

## Số liệu

- Trường: 15 (Xboss 15, chuẩn bị sửa 0)
- Hàm: 17 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 7 (Xboss 7); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 2, 'Trung bình': 3, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| deliverable_payment_plan | Tùy chỉnh Xboss | define | models/payment_plan.py:74 |
| hotfix_xb_website_cons_kpi_dashboard_04 | Tùy chỉnh Xboss | extend | models/deliverable_payment_plan.py:4 |
| hotfix_deliverable_payment_plan_01 | Tùy chỉnh Xboss | extend | models/deliverable_payment_plan.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | deliverable_payment_plan:90 | - |
| Contract Type | `type` | Selection | Tùy chỉnh Xboss | True | - | - | - | `customer` = Customer Contract; `subcontract` = Subcontractor Contract | deliverable_payment_plan:91 | - |
| From Date | `from_date` | Date | Tùy chỉnh Xboss | True | - | - | - | - | deliverable_payment_plan:95 | - |
| To Date | `to_date` | Date | Tùy chỉnh Xboss | True | - | - | - | - | deliverable_payment_plan:96 | - |
| Customer Contract | `customer_contract_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | sale.order | deliverable_payment_plan:97 | - |
| Subcontractor Contract | `subcontractor_contract_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | purchase.order | deliverable_payment_plan:98 | - |
| Partner | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_partner` (lưu) | res.partner | deliverable_payment_plan:99 | - |
| Project | `project_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | project.project | deliverable_payment_plan:100 | - |
| Lines | `line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | deliverable.payment.plan.line | deliverable_payment_plan:101 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | - | - | draft | - | `draft` = Draft; `confirm` = Confirm | deliverable_payment_plan:102 | hotfix_deliverable_payment_plan_01 |
| Total Project Amount | `total_project_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_total_project_amount` (lưu) | - | deliverable_payment_plan:106 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_currency_id` (lưu) | res.currency | deliverable_payment_plan:112 | - |
| S-Curve Mode | `s_curve_mode` | Selection | Tùy chỉnh Xboss | - | True | lambda self: self.env.company.s_curve_mode or 'month' | - | `month` = Month; `week` = Week | deliverable_payment_plan:118 | - |
| First Day of Week | `date_week_start` | Selection | Tùy chỉnh Xboss | - | - | 0 | - | `0` = Monday; `1` = Tuesday; `2` = Wednesday; `3` = Thursday; `4` = Friday; `5` = Saturday; `6` = Sunday | deliverable_payment_plan:123 | - |
| Cost Conversion Rate | `cost_conversion_rate` | Float | Tùy chỉnh Xboss | - | - | - | - | - | hotfix_xb_website_cons_kpi_dashboard_04:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `currency_id` | compute | ['type', 'customer_contract_id.currency_id', 'subcontractor_contract_id.currency_id'] | deliverable_payment_plan |
| `date_week_start` | field_default | 0 | deliverable_payment_plan |
| `from_date` | onchange | ['type', 'customer_contract_id', 'subcontractor_contract_id'] | deliverable_payment_plan _onchange_contract |
| `partner_id` | compute | ['type', 'customer_contract_id.partner_id', 'subcontractor_contract_id.partner_id'] | deliverable_payment_plan |
| `s_curve_mode` | field_default | lambda self: self.env.company.s_curve_mode or 'month' | deliverable_payment_plan |
| `state` | field_default | draft | hotfix_deliverable_payment_plan_01 |
| `to_date` | onchange | ['type', 'customer_contract_id', 'subcontractor_contract_id'] | deliverable_payment_plan _onchange_contract |
| `total_project_amount` | compute | ['type', 'customer_contract_id.amount_total', 'subcontractor_contract_id.amount_total'] | deliverable_payment_plan |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_contract` | type, customer_contract_id, subcontractor_contract_id | from_date, to_date | deliverable_payment_plan/models/payment_plan.py:141 |
| `_onchange_cost_conversion_rate` | cost_conversion_rate | - | hotfix_xb_website_cons_kpi_dashboard_04/models/deliverable_payment_plan.py:47 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `partner_id` | `_compute_partner` | Có | type, customer_contract_id.partner_id, subcontractor_contract_id.partner_id | deliverable_payment_plan/models/payment_plan.py:150 |
| `total_project_amount` | `_compute_total_project_amount` | Có | type, customer_contract_id.amount_total, subcontractor_contract_id.amount_total | deliverable_payment_plan/models/payment_plan.py:160 |
| `currency_id` | `_compute_currency_id` | Có | type, customer_contract_id.currency_id, subcontractor_contract_id.currency_id | deliverable_payment_plan/models/payment_plan.py:170 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Generate | `action_generate_lines` | object | state!='draft' | - | - | deliverable_payment_plan |
| Refresh | `action_refresh_lines` | object | not line_ids | - | - | deliverable_payment_plan |
| Generate Sample | `action_generate_sample` | object | state!='draft' | base.group_no_one | - | deliverable_payment_plan |
| unlink lines | `action_unlink_lines` | object | state!='draft' | base.group_no_one | - | deliverable_payment_plan |
| Confirm | `action_confirm` | object | state != 'draft' | - | - | deliverable_payment_plan |
| Reset to Draft | `action_reset_draft` | object | state != 'confirm' | - | - | deliverable_payment_plan |
| Cancel Plan | `action_cancel` | object | state == 'cancel' | - | - | hotfix_deliverable_payment_plan_01 |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_currency_id`
Decorator: `api.depends('type', 'customer_contract_id.currency_id', 'subcontractor_contract_id.currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deliverable_payment_plan | Tùy chỉnh Xboss | models/payment_plan.py:170 | Không | - | currency_id | - | - | - | - | gọi get_contract |

### `_compute_partner`
Decorator: `api.depends('type', 'customer_contract_id.partner_id', 'subcontractor_contract_id.partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deliverable_payment_plan | Tùy chỉnh Xboss | models/payment_plan.py:150 | Không | - | partner_id | - | - | - | - | gọi get_contract |

### `_compute_total_project_amount`
Decorator: `api.depends('type', 'customer_contract_id.amount_total', 'subcontractor_contract_id.amount_total')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deliverable_payment_plan | Tùy chỉnh Xboss | models/payment_plan.py:160 | Không | - | total_project_amount | - | - | - | - | gọi get_contract |

### `_get_kpi_cost_rates`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_xb_website_cons_kpi_dashboard_04 | Tùy chỉnh Xboss | models/deliverable_payment_plan.py:12 | Không | - | - | - | 2 | - | - | - |

### `_onchange_contract`
Decorator: `api.onchange('type', 'customer_contract_id', 'subcontractor_contract_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deliverable_payment_plan | Tùy chỉnh Xboss | models/payment_plan.py:141 | Không | - | from_date, to_date | - | - | - | - | gọi get_contract |

### `_onchange_cost_conversion_rate`
Decorator: `api.onchange('cost_conversion_rate')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_xb_website_cons_kpi_dashboard_04 | Tùy chỉnh Xboss | models/deliverable_payment_plan.py:47 | Không | - | - | - | - | - | - | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_deliverable_payment_plan_01 | Tùy chỉnh Xboss | models/deliverable_payment_plan.py:43 | Không | - | state | - | - | - | - | - |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deliverable_payment_plan | Tùy chỉnh Xboss | models/payment_plan.py:289 | Không | - | state | - | - | - | - | - |

### `action_generate_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deliverable_payment_plan | Tùy chỉnh Xboss | models/payment_plan.py:184 | Không | - | line_ids | - | - | - | Lines already exist; Missing date | - |

### `action_generate_sample`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deliverable_payment_plan | Tùy chỉnh Xboss | models/payment_plan.py:234 | Không | - | - | - | - | - | Generate lines first; Missing total project amount | - |

### `action_refresh_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deliverable_payment_plan | Tùy chỉnh Xboss | models/payment_plan.py:175 | Không | - | - | - | - | - | - | - |

### `action_reset_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deliverable_payment_plan | Tùy chỉnh Xboss | models/payment_plan.py:293 | Không | - | state | - | - | - | - | - |

### `action_unlink_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deliverable_payment_plan | Tùy chỉnh Xboss | models/payment_plan.py:297 | Không | - | - | - | - | - | - | - |

### `get_contract`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deliverable_payment_plan | Tùy chỉnh Xboss | models/payment_plan.py:280 | Không | - | - | - | - | - | - | - |

### `get_contract_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deliverable_payment_plan | Tùy chỉnh Xboss | models/payment_plan.py:277 | Không | - | - | - | - | - | - | gọi get_contract |

### `get_contracts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deliverable_payment_plan | Tùy chỉnh Xboss | models/payment_plan.py:265 | Không | - | contract_type | - | - | - | - | gọi get_contract_info |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_deliverable_payment_plan_01 | Tùy chỉnh Xboss | models/deliverable_payment_plan.py:29 | Có | 0/1 | - | - | 1 | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_payment_plan | Payment Plan | tree,form | - | - | deliverable_payment_plan |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_payment_plan | Payment Plan | menu_contruction_partner | - | deliverable_payment_plan |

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

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| rule_no_delete_confirmed_payment_plan | No delete confirmed payment plan | [('state', '!=', 'confirm')] | ['project.group_project_user'] | {'read': '0', 'write': '0', 'create': '0', 'unlink': '1'} | deliverable_payment_plan |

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
| raw_sql | Cao | hotfix_xb_website_cons_kpi_dashboard_04/models/deliverable_payment_plan.py:12 _get_kpi_cost_rates | 2 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | hotfix_deliverable_payment_plan_01/models/deliverable_payment_plan.py:29 init | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| sensitive_button_no_group | Trung bình | deliverable_payment_plan/views/payment_plan_views.xml view_payment_plan_form | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | deliverable_payment_plan/views/payment_plan_views.xml view_payment_plan_form | Nút Reset to Draft (action_reset_draft) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | hotfix_deliverable_payment_plan_01/views/deliverable_payment_plan_views.xml view_payment_plan_form_lock | Nút Cancel Plan (action_cancel) không giới hạn nhóm trên view |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Reset to Draft

- Điểm vào: Reset to Draft (hàm action_reset_draft)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. deliverable_payment_plan (models/payment_plan.py:293), Tùy chỉnh Xboss, không gọi super
- Trường được gán: state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Generate Sample

- Điểm vào: Generate Sample (hàm action_generate_sample)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. deliverable_payment_plan (models/payment_plan.py:234), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: Generate lines first; Missing total project amount
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Generate

- Điểm vào: Generate (hàm action_generate_lines)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. deliverable_payment_plan (models/payment_plan.py:184), Tùy chỉnh Xboss, không gọi super
- Trường được gán: line_ids
- Báo lỗi: Lines already exist; Missing date
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Confirm

- Điểm vào: Confirm (hàm action_confirm)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. deliverable_payment_plan (models/payment_plan.py:289), Tùy chỉnh Xboss, không gọi super
- Trường được gán: state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### unlink lines

- Điểm vào: unlink lines (hàm action_unlink_lines)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. deliverable_payment_plan (models/payment_plan.py:297), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Refresh

- Điểm vào: Refresh (hàm action_refresh_lines)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. deliverable_payment_plan (models/payment_plan.py:175), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Cancel Plan

- Điểm vào: Cancel Plan (hàm action_cancel)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. hotfix_deliverable_payment_plan_01 (models/deliverable_payment_plan.py:43), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
