# Hồ sơ kỹ thuật: `approval.support.mapping.payment.wizard`

Mô tả: Approval Support Mapping Payment Wizard  
Loại: transient  
Thuộc tính: _description=Approval Support Mapping Payment Wizard

## Số liệu

- Trường: 9 (Xboss 9, chuẩn bị sửa 0)
- Hàm: 4 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hotfix_approval_support_mapping_payment | Tùy chỉnh Xboss | define | wizard/approval_mapping_payment_wizard.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Allocation Line | `allocation_line_id` | Many2one | Tùy chỉnh Xboss | True | True | - | - | account.payment.allocation.line | hotfix_approval_support_mapping_payment:9 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `allocation_line_id.currency_id` | - | hotfix_approval_support_mapping_payment:15 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `allocation_line_id.company_id` | - | hotfix_approval_support_mapping_payment:19 | - |
| - | `journal_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `allocation_line_id.journal_id` | - | hotfix_approval_support_mapping_payment:23 | - |
| - | `communication` | Char | Tùy chỉnh Xboss | - | True | - | related `allocation_line_id.communication` | - | hotfix_approval_support_mapping_payment:27 | - |
| - | `residual_amount` | Monetary | Tùy chỉnh Xboss | - | True | - | related `allocation_line_id.residual_amount` | - | hotfix_approval_support_mapping_payment:31 | - |
| Payment Amount | `amount` | Monetary | Tùy chỉnh Xboss | True | - | - | - | - | hotfix_approval_support_mapping_payment:36 | - |
| Payment | `payment_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.payment | hotfix_approval_support_mapping_payment:41 | - |
| Payments | `payment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.payment | hotfix_approval_support_mapping_payment:45 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `communication` | related | allocation_line_id.communication | - |
| `company_id` | related | allocation_line_id.company_id | - |
| `currency_id` | related | allocation_line_id.currency_id | - |
| `journal_id` | related | allocation_line_id.journal_id | - |
| `payment_id` | onchange | ['payment_ids'] | hotfix_approval_support_mapping_payment _onchange_payment_ids |
| `payment_ids` | onchange | ['payment_id'] | hotfix_approval_support_mapping_payment _onchange_payment_id |
| `residual_amount` | related | allocation_line_id.residual_amount | - |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_payment_ids` | payment_ids | payment_id | hotfix_approval_support_mapping_payment/wizard/approval_mapping_payment_wizard.py:54 |
| `_onchange_payment_id` | payment_id | payment_ids | hotfix_approval_support_mapping_payment/wizard/approval_mapping_payment_wizard.py:61 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Apply | `action_apply` | object | - | - | - | hotfix_approval_support_mapping_payment |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_onchange_payment_id`
Decorator: `api.onchange('payment_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_approval_support_mapping_payment | Tùy chỉnh Xboss | wizard/approval_mapping_payment_wizard.py:61 | Không | - | payment_ids | - | - | - | - | - |

### `_onchange_payment_ids`
Decorator: `api.onchange('payment_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_approval_support_mapping_payment | Tùy chỉnh Xboss | wizard/approval_mapping_payment_wizard.py:54 | Không | - | payment_id | - | - | - | - | - |

### `_prepare_payment_links`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_approval_support_mapping_payment | Tùy chỉnh Xboss | wizard/approval_mapping_payment_wizard.py:65 | Không | - | - | - | - | - | - | - |

### `action_apply`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_approval_support_mapping_payment | Tùy chỉnh Xboss | wizard/approval_mapping_payment_wizard.py:75 | Không | - | amount, payment_id, payment_ids | - | - | - | You are not allowed to map allocation payments. | mở ir.actions.act_window_close; gọi _prepare_payment_links |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_approval_support_mapping_payment_wizard | Map Payment | form | - | - | hotfix_approval_support_mapping_payment |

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
| `group_approval_support_mapping_payment` | RWCD | hotfix_approval_support_mapping_payment |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `hotfix_approval_support_mapping_payment.group_approval_support_mapping_payment` | Approval Support Mapping Payment | - |
