# Hồ sơ kỹ thuật: `account.fiscal.position`

Mô tả: Fiscal Position  
Loại: model  
Thuộc tính: _description=Fiscal Position, _order=sequence, _check_company_auto=True

## Số liệu

- Trường: 20 (Xboss 1, chuẩn bị sửa 0)
- Hàm: 19 (ghi đè hàm chuẩn 2, ghi đè không gọi super 0)
- Nút: 1 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 2}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account | Chuẩn Odoo | define | models/partner.py:18 |
| xb_account_base | Tùy chỉnh Xboss | extend | models/account_fiscal_position.py:4 |
| xb_account | Tùy chỉnh Xboss | extend | models/account_fiscal_position.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `sequence` | Integer | Chuẩn Odoo | - | - | - | - | - | account:25 | - |
| Fiscal Position | `name` | Char | Chuẩn Odoo | True | - | - | - | - | account:26 | - |
| - | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | account:27 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | True | True | lambda self: self.env.company | - | res.company | account:29 | - |
| Account Mapping | `account_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.fiscal.position.account | account:33 | - |
| Tax Mapping | `tax_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.fiscal.position.tax | account:34 | - |
| Notes | `note` | Html | Chuẩn Odoo | - | - | - | - | - | account:35 | - |
| Detect Automatically | `auto_apply` | Boolean | Chuẩn Odoo | - | - | - | - | - | account:36 | - |
| VAT required | `vat_required` | Boolean | Chuẩn Odoo | - | - | - | - | - | account:37 | - |
| Company Country | `company_country_id` | Many2one | Chuẩn Odoo | - | - | - | related `company_id.account_fiscal_country_id` | - | account:38 | - |
| Company Fiscal Country Code | `fiscal_country_codes` | Char | Chuẩn Odoo | - | - | - | related `company_country_id.code` | - | account:39 | - |
| Country | `country_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.country | account:40 | - |
| Country Group | `country_group_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.country.group | account:42 | - |
| Federal States | `state_ids` | Many2many | Chuẩn Odoo | - | - | - | - | res.country.state | account:44 | - |
| Zip Range From | `zip_from` | Char | Chuẩn Odoo | - | - | - | - | - | account:45 | - |
| Zip Range To | `zip_to` | Char | Chuẩn Odoo | - | - | - | - | - | account:46 | - |
| - | `states_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_states_count` | - | account:48 | - |
| Foreign Tax ID | `foreign_vat` | Char | Chuẩn Odoo | - | - | - | - | - | account:49 | - |
| - | `foreign_vat_header_mode` | Selection | Chuẩn Odoo | - | - | - | compute `_compute_foreign_vat_header_mode` | `templates_found` = Templates Found; `no_template` = No Template | account:53 | - |
| Apply For | `apply_for` | Selection | Tùy chỉnh Xboss | - | - | - | - | `person` = Individual; `company` = Company | xb_account_base:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | account |
| `company_country_id` | related | company_id.account_fiscal_country_id | - |
| `company_id` | field_default | lambda self: self.env.company | account |
| `fiscal_country_codes` | related | company_country_id.code | - |
| `foreign_vat_header_mode` | compute | ['foreign_vat', 'country_id'] | account |
| `state_ids` | onchange | ['country_id'] | account _onchange_country_id |
| `state_ids` | onchange | ['country_group_id'] | account _onchange_country_group_id |
| `states_count` | onchange | ['country_id'] | account _onchange_country_id |
| `states_count` | compute | - | account |
| `zip_from` | create_override | - | account |
| `zip_from` | onchange | ['country_id'] | account _onchange_country_id |
| `zip_from` | onchange | ['country_group_id'] | account _onchange_country_group_id |
| `zip_to` | create_override | - | account |
| `zip_to` | onchange | ['country_id'] | account _onchange_country_id |
| `zip_to` | onchange | ['country_group_id'] | account _onchange_country_group_id |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_country_id` | country_id | state_ids, states_count, zip_from, zip_to | account/models/partner.py:148 |
| `_onchange_country_group_id` | country_group_id | state_ids, zip_from, zip_to | account/models/partner.py:155 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `states_count` | `_compute_states_count` | Không | - | account/models/partner.py:61 |
| `foreign_vat_header_mode` | `_compute_foreign_vat_header_mode` | Không | foreign_vat, country_id | account/models/partner.py:66 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_zip` | zip_from, zip_to | Invalid "Zip Range", You have to configure both "From" and "To" values for the zip range and "To" should be greater than "From". | account/models/partner.py:81 |
| `_validate_foreign_vat_country` | country_id, country_group_id, state_ids, foreign_vat | A fiscal position with a foreign VAT already exists in this region.; You cannot create a fiscal position with a country outside of the selected country group.; The country code of the foreign VAT number does not match any country in the group.; You cannot create a fiscal position with a foreign VAT within your fiscal country without assigning it a state. | account/models/partner.py:87 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| here | `action_create_foreign_taxes` | object | - | - | - | account |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_fiscal_position`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:243 | Không | - | - | - | - | - | - | ref base.europe; gọi _get_fpos_by_region |
| 2 | xb_account_base | Tùy chỉnh Xboss | models/account_fiscal_position.py:13 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |

### `_get_fpos_by_region`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:188 | Không | - | - | - | - | - | - | gọi _prepare_fpos_base_domain |
| 2 | xb_account_base | Tùy chỉnh Xboss | models/account_fiscal_position.py:31 | Có | 2/0 | - | - | - | - | - | ghi đè chuẩn; gọi _get_fpos_by_region_and_apply_for |

### `_check_zip`
Decorator: `api.constrains('zip_from', 'zip_to')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:81 | Không | - | - | - | - | - | Invalid "Zip Range", You have to configure both "From" and "To" values for the zip range and "To" should be greater than "From". | - |

### `_compute_foreign_vat_header_mode`
Decorator: `api.depends('foreign_vat', 'country_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:66 | Không | - | foreign_vat_header_mode | - | - | - | - | - |

### `_compute_states_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:61 | Không | - | states_count | - | - | - | - | - |

### `_convert_zip_values`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:161 | Không | - | - | - | - | - | - | - |

### `_get_fpos_by_region_and_apply_for`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_base | Tùy chỉnh Xboss | models/account_fiscal_position.py:60 | Không | - | - | - | - | - | - | - |

### `_get_vat_valid`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:231 | Không | - | - | - | - | - | - | - |

### `_inverse_foreign_vat`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:57 | Không | - | - | - | - | - | - | - |

### `_onchange_country_group_id`
Decorator: `api.onchange('country_group_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:155 | Không | - | state_ids, zip_from, zip_to | - | - | - | - | - |

### `_onchange_country_id`
Decorator: `api.onchange('country_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:148 | Không | - | state_ids, states_count, zip_from, zip_to | - | - | - | - | - |

### `_prepare_fpos_base_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:235 | Không | - | - | - | - | - | - | - |

### `_validate_foreign_vat_country`
Decorator: `api.constrains('country_id', 'country_group_id', 'state_ids', 'foreign_vat')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:87 | Không | - | - | - | - | - | A fiscal position with a foreign VAT already exists in this region.; You cannot create a fiscal position with a country outside of the selected country group.; The country code of the foreign VAT numb | - |

### `action_create_foreign_taxes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:280 | Không | - | - | - | - | 1 | Only Accounting managers can create foreign taxes. | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:171 | Có | 1/0 | zip_from, zip_to | tạo ? | - | - | - | gọi _convert_zip_values |

### `map_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:130 | Không | - | - | - | - | - | - | - |

### `map_accounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:136 | Không | - | - | - | - | - | - | - |

### `map_tax`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:121 | Không | - | - | - | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/partner.py:179 | Có | 3/0 | zip_from, zip_to | - | - | - | - | gọi _convert_zip_values |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_account_fiscal_position_form | Fiscal Positions | tree,kanban,form | - | - | account |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_action_account_fiscal_position_form | - | - | - | account |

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
| account_fiscal_position_comp_rule | Account fiscal Mapping company rule | [('company_id', 'parent_of', company_ids)] | - | - | account |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `account.group_account_manager` | RWCD | account |
| `base.group_user` | R--- | account |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `account.group_account_manager` | Billing Administrator | group_account_invoice |
| `xb_account_accountant.account.group_account_manager` | Administrator | account.group_account_invoice, account.group_account_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| overrides_core | Thông tin | xb_account_base/models/account_fiscal_position.py:31 _get_fpos_by_region | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_base/models/account_fiscal_position.py:13 _get_fiscal_position | Ghi đè hàm chuẩn Odoo |
