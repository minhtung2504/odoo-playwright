# Hồ sơ kỹ thuật: `purchase.requisition.payment.wizard`

Mô tả: Purchase Requisition Advance Payment Wizard  
Loại: transient  
Thuộc tính: _description=Purchase Requisition Advance Payment Wizard

## Số liệu

- Trường: 8 (Xboss 8, chuẩn bị sửa 0)
- Hàm: 7 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_purchase_requisition | Tùy chỉnh Xboss | define | wizard/purchase_requisition_payment_wizard.py:8 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Origin | `origin` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_from_active_order` | - | xb_purchase_requisition:18 | - |
| Payment Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_from_active_order` | res.currency | xb_purchase_requisition:19 | - |
| Advance Pay Amount | `payment_amount` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_purchase_requisition:21 | - |
| Payment Date | `date` | Date | Tùy chỉnh Xboss | True | - | fields.Date.context_today | - | - | xb_purchase_requisition:22 | - |
| Payment (Journal) | `journal_id` | Many2one | Tùy chỉnh Xboss | True | - | _default_journal_id | - | account.journal | xb_purchase_requisition:23 | - |
| Payment Method | `payment_method_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.payment.method.line | xb_purchase_requisition:24 | - |
| - | `available_payment_method_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_payment_method_line_fields` | account.payment.method.line | xb_purchase_requisition:25 | - |
| Purchase Requisition | `requisition_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | purchase.requisition | xb_purchase_requisition:26 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `available_payment_method_line_ids` | compute | ['journal_id'] | xb_purchase_requisition |
| `currency_id` | compute | ['journal_id'] | xb_purchase_requisition |
| `date` | field_default | fields.Date.context_today | xb_purchase_requisition |
| `journal_id` | field_default | _default_journal_id | xb_purchase_requisition |
| `origin` | compute | ['journal_id'] | xb_purchase_requisition |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `origin` | `_compute_from_active_order` | Không | journal_id | xb_purchase_requisition/wizard/purchase_requisition_payment_wizard.py:32 |
| `currency_id` | `_compute_from_active_order` | Không | journal_id | xb_purchase_requisition/wizard/purchase_requisition_payment_wizard.py:32 |
| `available_payment_method_line_ids` | `_compute_payment_method_line_fields` | Không | journal_id | xb_purchase_requisition/wizard/purchase_requisition_payment_wizard.py:39 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `validate_advance_amount` | payment_amount, currency_id | Amount of advance must be positive.; Amount of advance is greater than residual amount on %s | xb_purchase_requisition/wizard/purchase_requisition_payment_wizard.py:46 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Create | `make_advance_payment` | object | - | - | - | xb_purchase_requisition |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_from_active_order`
Decorator: `api.depends('journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition | Tùy chỉnh Xboss | wizard/purchase_requisition_payment_wizard.py:32 | Không | - | currency_id, origin | - | - | - | - | - |

### `_compute_payment_method_line_fields`
Decorator: `api.depends('journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition | Tùy chỉnh Xboss | wizard/purchase_requisition_payment_wizard.py:39 | Không | - | available_payment_method_line_ids | - | - | - | - | - |

### `_default_journal_id`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition | Tùy chỉnh Xboss | wizard/purchase_requisition_payment_wizard.py:14 | Không | - | - | - | - | - | - | - |

### `_prepare_payment_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition | Tùy chỉnh Xboss | wizard/purchase_requisition_payment_wizard.py:55 | Không | - | - | - | - | - | - | gọi get_active_order |

### `get_active_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition | Tùy chỉnh Xboss | wizard/purchase_requisition_payment_wizard.py:28 | Không | - | - | - | - | - | - | - |

### `make_advance_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition | Tùy chỉnh Xboss | wizard/purchase_requisition_payment_wizard.py:71 | Không | - | - | tạo account.payment | - | 1 | - | gọi _prepare_payment_values |

### `validate_advance_amount`
Decorator: `api.constrains('payment_amount', 'currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition | Tùy chỉnh Xboss | wizard/purchase_requisition_payment_wizard.py:46 | Không | - | - | - | - | - | Amount of advance must be positive.; Amount of advance is greater than residual amount on %s | gọi get_active_order |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_view_purchase_requisition_payment_wizard_view | Register Payment | form | - | - | xb_purchase_requisition |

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
| `base.group_user` | RWCD | xb_purchase_requisition |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `purchase.base.group_user` | - | purchase.group_send_reminder |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | xb_purchase_requisition/wizard/purchase_requisition_payment_wizard.py:71 make_advance_payment | Chạy quyền hệ thống (1 chỗ) |
