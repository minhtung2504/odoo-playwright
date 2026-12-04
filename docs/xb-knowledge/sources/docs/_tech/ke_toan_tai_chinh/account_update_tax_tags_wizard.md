# Hồ sơ kỹ thuật: `account.update.tax.tags.wizard`

Mô tả: Update Tax Tags Wizard  
Loại: transient  
Thuộc tính: _description=Update Tax Tags Wizard

## Số liệu

- Trường: 3 (Xboss 0, chuẩn bị sửa 0)
- Hàm: 5 (ghi đè hàm chuẩn 1, ghi đè không gọi super 0)
- Nút: 1 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 1}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account_update_tax_tags | Chuẩn Odoo | define | wizard/account_update_tax_tags_wizard.py:6 |
| xb_account_counterpart_account_update_tax_tags | Tùy chỉnh Xboss | extend | wizard/account_update_tax_tags_wizard.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `company_id` | Many2one | Chuẩn Odoo | True | True | lambda self: self.env.company | - | res.company | account_update_tax_tags:10 | - |
| Starting from | `date_from` | Date | Chuẩn Odoo | True | False | - | compute `_compute_date_from` (lưu) | - | account_update_tax_tags:11 | - |
| - | `display_lock_date_warning` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_display_lock_date_warning` | - | account_update_tax_tags:19 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | field_default | lambda self: self.env.company | account_update_tax_tags |
| `date_from` | compute | ['company_id'] | account_update_tax_tags |
| `display_lock_date_warning` | compute | ['date_from'] | account_update_tax_tags |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `date_from` | `_compute_date_from` | Có | company_id | account_update_tax_tags/wizard/account_update_tax_tags_wizard.py:23 |
| `display_lock_date_warning` | `_compute_display_lock_date_warning` | Không | date_from | account_update_tax_tags/wizard/account_update_tax_tags_wizard.py:29 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Update | `update_amls_tax_tags` | object | - | - | - | account_update_tax_tags |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_modify_tag_to_aml_relation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_update_tax_tags | Chuẩn Odoo | wizard/account_update_tax_tags_wizard.py:35 | Không | - | - | - | 1 | - | - | - |
| 2 | xb_account_counterpart_account_update_tax_tags | Tùy chỉnh Xboss | wizard/account_update_tax_tags_wizard.py:11 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_date_from`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_update_tax_tags | Chuẩn Odoo | wizard/account_update_tax_tags_wizard.py:23 | Không | - | date_from | - | - | - | - | - |

### `_compute_display_lock_date_warning`
Decorator: `api.depends('date_from')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_update_tax_tags | Chuẩn Odoo | wizard/account_update_tax_tags_wizard.py:29 | Không | - | display_lock_date_warning | - | - | - | - | - |

### `_recompute_tax_audit_string`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_counterpart_account_update_tax_tags | Tùy chỉnh Xboss | wizard/account_update_tax_tags_wizard.py:7 | Có | 0/0 | - | - | - | - | - | - |

### `update_amls_tax_tags`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_update_tax_tags | Chuẩn Odoo | wizard/account_update_tax_tags_wizard.py:172 | Không | - | - | - | - | - | Update with children taxes that are child of multiple parents is not supported. | gọi _modify_tag_to_aml_relation |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_open_wizard | Update tax tags on existing Journal Entries | form | - | - | account_update_tax_tags |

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
| `account.group_account_manager` | RWC- | account_update_tax_tags |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_manager` | Billing Administrator | group_account_invoice |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| overrides_core | Thông tin | xb_account_counterpart_account_update_tax_tags/wizard/account_update_tax_tags_wizard.py:11 _modify_tag_to_aml_relation | Ghi đè hàm chuẩn Odoo |
