# Hồ sơ kỹ thuật: `account.fiscal.position.account`

Mô tả: Accounts Mapping of Fiscal Position  
Loại: model  
Thuộc tính: _description=Accounts Mapping of Fiscal Position, _rec_name=position_id, _check_company_auto=True

## Số liệu

- Trường: 5 (Xboss 1, chuẩn bị sửa 1)
- Hàm: 2 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account | Chuẩn Odoo | define | models/partner.py:312 |
| xb_account | Tùy chỉnh Xboss | extend | models/account_fiscal_position.py:9 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Fiscal Position | `position_id` | Many2one | Chuẩn Odoo | True | - | - | - | account.fiscal.position | account:319 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | - | - | - | related `position_id.company_id` | res.company | account:321 | - |
| Source Account | `account_src_id` | Many2one | Chuẩn bị ghi đè | True | - | - | - | account.account | account:322 | xb_account |
| Account to Use Instead | `account_dest_id` | Many2one | Chuẩn Odoo | True | - | - | - | account.account | account:325 | - |
| Src Account Type | `src_account_type` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_src_account_type` | - | xb_account:12 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | related | position_id.company_id | - |
| `src_account_type` | compute | ['account_src_id'] | xb_account |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `src_account_type` | `_compute_src_account_type` | Không | account_src_id | xb_account/models/account_fiscal_position.py:16 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_constrains_account_mapping_type` | account_src_id, account_dest_id | Account Mapping: Account to Use Instead must be same type with source account (apply only for type Receivable/Payable) | xb_account/models/account_fiscal_position.py:24 |
| SQL `account_src_dest_uniq` | unique (position_id,account_src_id,account_dest_id) | An account fiscal position could be defined only one time on same accounts. | account/models/partner.py:312 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_src_account_type`
Decorator: `api.depends('account_src_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_fiscal_position.py:16 | Không | - | src_account_type | - | - | - | - | - |

### `_constrains_account_mapping_type`
Decorator: `api.constrains('account_src_id', 'account_dest_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_fiscal_position.py:24 | Không | - | - | - | - | - | Account Mapping: Account to Use Instead must be same type with source account (apply only for type Receivable/Payable) | - |


## Action mở màn hình

không có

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
| field_not_on_view | Thấp | xb_account/models/account_fiscal_position.py:12 | Trường src_account_type không có trên view nào đã quét |
