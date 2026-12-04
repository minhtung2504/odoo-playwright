# Hồ sơ kỹ thuật: `account.business.offset.type`

Mô tả: Business Offset Type  
Loại: model  
Thuộc tính: _description=Business Offset Type, _order=sequence, name, id

## Số liệu

- Trường: 12 (Xboss 12, chuẩn bị sửa 0)
- Hàm: 4 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_business_offset | Tùy chỉnh Xboss | define | models/account_business_offset_type.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_account_business_offset:15 | - |
| - | `sequence` | Integer | Tùy chỉnh Xboss | - | - | 10 | - | - | xb_account_business_offset:16 | - |
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_account_business_offset:17 | - |
| Code | `code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_business_offset:18 | - |
| Type | `offset_type` | Selection | Tùy chỉnh Xboss | True | - | same_partner | - | `same_partner` = Same Partner AP/AR; `vendor_vendor` = Vendor / Vendor; `vendor_customer` = Vendor / Customer; `customer_customer` = Customer / Customer; `advance_vendor` = Advance / Vendor | xb_account_business_offset:19 | - |
| Debit Account | `debit_account_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | account.account | xb_account_business_offset:26 | - |
| Credit Account | `credit_account_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | account.account | xb_account_business_offset:28 | - |
| Journal | `journal_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | account.journal | xb_account_business_offset:30 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company | - | res.company | xb_account_business_offset:32 | - |
| Business Offsets | `offset_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.business.offset | xb_account_business_offset:33 | - |
| - | `is_locked` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_locked` | - | xb_account_business_offset:34 | - |
| - | `auto_post` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_account_business_offset:35 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_account_business_offset |
| `auto_post` | field_default | - | xb_account_business_offset |
| `company_id` | field_default | lambda self: self.env.company | xb_account_business_offset |
| `is_locked` | compute | ['offset_ids'] | xb_account_business_offset |
| `offset_type` | field_default | same_partner | xb_account_business_offset |
| `sequence` | field_default | 10 | xb_account_business_offset |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `is_locked` | `_compute_is_locked` | Không | offset_ids | xb_account_business_offset/models/account_business_offset_type.py:38 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_is_locked`
Decorator: `api.depends('offset_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset_type.py:38 | Không | - | is_locked | - | - | - | - | - |

### `_get_locked_types`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset_type.py:42 | Không | - | - | - | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset_type.py:60 | Có | 2/0 | - | - | - | - | Cannot delete type(s) already used by business offset records: %(names)s | gọi _get_locked_types |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset_type.py:45 | Có | 1/0 | - | - | - | - | Cannot modify %(fields)s on type(s) already used by business offset records: %(names)s | gọi _get_locked_types |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_account_business_offset_type | Business Offset Types | tree,form | - | {} | xb_account_business_offset |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_account_business_offset_type | Business Offset Types | account.account_account_menu | group_account_business_offset_admin | xb_account_business_offset |
| menu_account_business_offset_type_jcs | Business Offset Types | odoo_job_costing_management.menu_job_cost_configuration | group_account_business_offset_admin | xb_account_business_offset |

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
| account_business_offset_type_company_rule | Business Offset Type Multi-company | ['\|', ('company_id', '=', False), ('company_id', 'in', company_ids)] | - | - | xb_account_business_offset |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `group_account_business_offset_user` | R--- | xb_account_business_offset |
| `group_account_business_offset_admin` | RWCD | xb_account_business_offset |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_account_business_offset.group_account_business_offset_user` | User | account.group_account_invoice |
| `xb_account_business_offset.group_account_business_offset_admin` | Admin | group_account_business_offset_user, account.group_account_manager |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_account_business_offset/models/account_business_offset_type.py:33 | Trường offset_ids không có trên view nào đã quét |
