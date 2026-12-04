# Hồ sơ kỹ thuật: `account.account.tag`

Mô tả: Account Tag  
Loại: model  
Thuộc tính: _description=Account Tag

## Số liệu

- Trường: 8 (Xboss 2, chuẩn bị sửa 1)
- Hàm: 8 (ghi đè hàm chuẩn 1, ghi đè không gọi super 1)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 1, 'Trung bình': 0, 'Thấp': 1, 'Thông tin': 1}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account | Chuẩn Odoo | define | models/account_account_tag.py:8 |
| l10n_vn_xb | Tùy chỉnh Xboss | extend | models/account_account_tag.py:4 |
| xb_account_report_filter_account_tag | Tùy chỉnh Xboss | extend | models/account_account_tag.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Tag Name | `name` | Char | Chuẩn Odoo | True | - | - | - | - | account:12 | - |
| - | `applicability` | Selection | Chuẩn bị ghi đè | True | - | accounts | - | `accounts` = Accounts; `taxes` = Taxes; `products` = Products | account:13 | xb_account_report_filter_account_tag |
| Color Index | `color` | Integer | Chuẩn Odoo | - | - | - | - | - | account:14 | - |
| - | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | account:15 | - |
| Negate Tax Balance | `tax_negate` | Boolean | Chuẩn Odoo | - | - | - | - | - | account:16 | - |
| Country | `country_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.country | account:17 | - |
| Code | `code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | l10n_vn_xb:7 | - |
| Level | `level` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_report_filter_account_tag:11 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | account |
| `applicability` | field_default | accounts | xb_account_report_filter_account_tag |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_unlink_except_master_tags` | - | You cannot delete this account tag (%s), it is used on the chart of account definition. | account/models/account_account_tag.py:79 |
| SQL `name_uniq` | unique(name, applicability, country_id) | A tag with the same name and applicability already exists in this country. | account/models/account_account_tag.py:8 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_display_name`
Decorator: `api.depends('applicability', 'country_id', 'code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_account_tag.py:23 | Có | 0/1 | - | - | - | - | - | - |
| 2 | l10n_vn_xb | Tùy chỉnh Xboss | models/account_account_tag.py:10 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |

### `_get_related_tax_report_expressions`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_account_tag.py:62 | Không | - | - | - | - | - | - | - |

### `_get_tax_tags`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_account_tag.py:41 | Không | - | - | - | - | - | - | gọi _get_tax_tags_domain |

### `_get_tax_tags_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_account_tag.py:51 | Không | - | - | - | - | - | - | - |

### `_translate_tax_tags`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_account_tag.py:90 | Không | - | - | - | 1 | - | - | - |

### `_unlink_except_master_tags`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_account_tag.py:79 | Không | - | - | - | - | - | You cannot delete this account tag (%s), it is used on the chart of account definition. | ref f'account.{master_xmlid}' |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_account_tag.py:34 | Có | 0/2 | - | tạo ? | - | - | - | gọi _translate_tax_tags |

### `name_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb | Tùy chỉnh Xboss | models/account_account_tag.py:18 | Không | - | - | - | - | - | - | **ghi đè không super** |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| account_tag_action | Account Tags | tree,form | - | - | xb_account_accountant |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| account_tag_menu | - | account.account_account_menu | base.group_no_one | xb_account_accountant |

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
| `base.group_user` | R--- | account |
| `account.group_account_user` | RWCD | account |
| `account.group_account_readonly` | R--- | account |
| `account.group_account_invoice` | R--- | account |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `account.group_account_readonly` | Show Accounting Features - Readonly | base.group_user |
| `account.group_account_invoice` | Billing | base.group_user |
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |
| `xb_account_accountant.account.group_account_readonly` | Auditor - Readonly | - |
| `xb_account_accountant.account.group_account_user` | Accountant | account.group_account_readonly |
| `xb_account_accountant.account.group_account_invoice` | - | - |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | l10n_vn_xb/models/account_account_tag.py:18 name_search | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| field_not_on_view | Thấp | l10n_vn_xb/models/account_account_tag.py:7 | Trường code không có trên view nào đã quét |
| overrides_core | Thông tin | l10n_vn_xb/models/account_account_tag.py:10 _compute_display_name | Ghi đè hàm chuẩn Odoo |
