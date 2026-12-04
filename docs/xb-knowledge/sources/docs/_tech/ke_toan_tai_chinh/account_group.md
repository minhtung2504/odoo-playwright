# Hồ sơ kỹ thuật: `account.group`

Mô tả: Account Group  
Loại: model  
Thuộc tính: _description=Account Group, _order=code_prefix_start, _check_company_auto=True

## Số liệu

- Trường: 7 (Xboss 1, chuẩn bị sửa 0)
- Hàm: 12 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account | Chuẩn Odoo | define | models/account_account.py:805 |
| xb_account | Tùy chỉnh Xboss | extend | models/account_group.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `parent_id` | Many2one | Chuẩn Odoo | - | True | - | - | account.group | account:812 | - |
| - | `parent_path` | Char | Chuẩn Odoo | - | - | - | - | - | account:813 | - |
| - | `name` | Char | Chuẩn Odoo | True | - | - | - | - | account:814 | - |
| - | `code_prefix_start` | Char | Chuẩn Odoo | - | False | - | compute `_compute_code_prefix_start` (lưu) | - | account:815 | - |
| - | `code_prefix_end` | Char | Chuẩn Odoo | - | False | - | compute `_compute_code_prefix_end` (lưu) | - | account:816 | - |
| - | `company_id` | Many2one | Chuẩn Odoo | True | True | lambda self: self.env.company.root_id | - | res.company | account:817 | - |
| Type | `account_type` | Selection | Tùy chỉnh Xboss | - | - | - | - | `XB_ACCOUNT_TYPE` | xb_account:9 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `code_prefix_end` | compute | ['code_prefix_start'] | account |
| `code_prefix_start` | compute | ['code_prefix_end'] | account |
| `company_id` | field_default | lambda self: self.env.company.root_id | account |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `code_prefix_start` | `_compute_code_prefix_start` | Có | code_prefix_end | account/models/account_account.py:834 |
| `code_prefix_end` | `_compute_code_prefix_end` | Có | code_prefix_start | account/models/account_account.py:828 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_constraint_prefix_overlap` | code_prefix_start, code_prefix_end | Account Groups with the same granularity can't overlap | account/models/account_account.py:858 |
| `_check_parent_not_circular` | parent_id | You cannot create recursive groups. | account/models/account_account.py:886 |
| SQL `check_length_prefix` | CHECK(char_length(COALESCE(code_prefix_start, '')) = char_length(COALESCE(code_prefix_end, ''))) | The length of the starting and the ending code prefix must be the same | account/models/account_account.py:805 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_adapt_accounts_for_account_groups`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_account.py:913 | Không | - | - | - | 1 | - | - | - |

### `_adapt_parent_account_group`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_account.py:964 | Không | - | - | - | 1 | - | - | - |

### `_check_parent_not_circular`
Decorator: `api.constrains('parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_account.py:886 | Không | - | - | - | - | - | You cannot create recursive groups. | - |

### `_compute_code_prefix_end`
Decorator: `api.depends('code_prefix_start')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_account.py:828 | Không | - | code_prefix_end | - | - | - | - | - |

### `_compute_code_prefix_start`
Decorator: `api.depends('code_prefix_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_account.py:834 | Không | - | code_prefix_start | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('code_prefix_start', 'code_prefix_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_account.py:840 | Không | - | - | - | - | - | - | - |

### `_constraint_prefix_overlap`
Decorator: `api.constrains('code_prefix_start', 'code_prefix_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_account.py:858 | Không | - | - | - | 1 | - | Account Groups with the same granularity can't overlap | - |

### `_name_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_account.py:849 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_sanitize_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_account.py:878 | Không | - | - | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_account.py:891 | Có | 0/3 | - | tạo ? | - | - | - | gọi _sanitize_vals |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_account.py:904 | Có | 1/0 | group_id, parent_id | - | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_account.py:897 | Có | 0/2 | - | - | - | - | - | gọi _adapt_accounts_for_account_groups,_adapt_parent_account_group,_sanitize_vals |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_account_group_tree | Account Groups | tree,form | - | - | xb_account_accountant |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_account_group | - | account.account_account_menu | base.group_no_one | xb_account_accountant |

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
| account_group_comp_rule | Account Group multi-company | [('company_id', 'parent_of', company_ids)] | - | - | account |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `account.group_account_manager` | RWCD | account |
| `account.group_account_readonly` | R--- | account |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_readonly` | Show Accounting Features - Readonly | base.group_user |
| `account.group_account_manager` | Billing Administrator | group_account_invoice |
| `xb_account_accountant.account.group_account_readonly` | Auditor - Readonly | - |
| `xb_account_accountant.account.group_account_manager` | Administrator | account.group_account_invoice, account.group_account_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_account/models/account_group.py:9 | Trường account_type không có trên view nào đã quét |
