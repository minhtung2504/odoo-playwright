# Hồ sơ kỹ thuật: `account.business.offset.line`

Mô tả: Business Offset Line  
Loại: model  
Thuộc tính: _description=Business Offset Line, _order=date, id

## Số liệu

- Trường: 11 (Xboss 11, chuẩn bị sửa 0)
- Hàm: 3 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 11, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_business_offset | Tùy chỉnh Xboss | define | models/account_business_offset.py:812 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Business Offset | `offset_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | account.business.offset | xb_account_business_offset:817 | - |
| - | `side` | Selection | Tùy chỉnh Xboss | True | - | - | - | `debit` = Debit; `credit` = Credit | xb_account_business_offset:818 | - |
| Journal Item | `move_line_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | account.move.line | xb_account_business_offset:819 | - |
| Document | `move_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `move_line_id.move_id` | - | xb_account_business_offset:820 | - |
| Number | `move_name` | Char | Tùy chỉnh Xboss | - | - | - | related `move_line_id.move_id.name` | - | xb_account_business_offset:821 | - |
| - | `date` | Date | Tùy chỉnh Xboss | - | - | - | related `move_line_id.date` | - | xb_account_business_offset:822 | - |
| - | `date_maturity` | Date | Tùy chỉnh Xboss | - | - | - | related `move_line_id.date_maturity` | - | xb_account_business_offset:823 | - |
| Partner | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `move_line_id.partner_id` | - | xb_account_business_offset:824 | - |
| Residual | `amount_residual` | Monetary | Tùy chỉnh Xboss | - | - | - | related `move_line_id.amount_residual` | - | xb_account_business_offset:825 | - |
| To Reconcile | `amount_to_reconcile` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_business_offset:826 | - |
| - | `company_currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `offset_id.company_id.currency_id` | - | xb_account_business_offset:827 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `amount_residual` | related | move_line_id.amount_residual | - |
| `amount_to_reconcile` | onchange | ['amount_to_reconcile'] | xb_account_business_offset _onchange_amount |
| `company_currency_id` | related | offset_id.company_id.currency_id | - |
| `date` | related | move_line_id.date | - |
| `date_maturity` | related | move_line_id.date_maturity | - |
| `move_id` | related | move_line_id.move_id | - |
| `move_name` | related | move_line_id.move_id.name | - |
| `partner_id` | related | move_line_id.partner_id | - |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_amount` | amount_to_reconcile | amount_to_reconcile | xb_account_business_offset/models/account_business_offset.py:844 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_draft_only` | offset_id, amount_to_reconcile | Reconciliation lines can only be modified in Draft state.; Allocated amount cannot be negative. | xb_account_business_offset/models/account_business_offset.py:830 |
| `_unlink_only_in_draft` | - | Reconciliation lines can only be removed in Draft state. | xb_account_business_offset/models/account_business_offset.py:838 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_draft_only`
Decorator: `api.constrains('offset_id', 'amount_to_reconcile')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:830 | Không | - | - | - | - | - | Reconciliation lines can only be modified in Draft state.; Allocated amount cannot be negative. | - |

### `_onchange_amount`
Decorator: `api.onchange('amount_to_reconcile')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:844 | Không | - | amount_to_reconcile | - | - | - | - | - |

### `_unlink_only_in_draft`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:838 | Không | - | - | - | - | - | Reconciliation lines can only be removed in Draft state. | - |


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
| `group_account_business_offset_user` | RWCD | xb_account_business_offset |
| `group_account_business_offset_admin` | RWCD | xb_account_business_offset |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_account_business_offset.group_account_business_offset_user` | User | account.group_account_invoice |
| `xb_account_business_offset.group_account_business_offset_admin` | Admin | group_account_business_offset_user, account.group_account_manager |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_account_business_offset/models/account_business_offset.py:817 | Trường offset_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_business_offset/models/account_business_offset.py:818 | Trường side không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_business_offset/models/account_business_offset.py:819 | Trường move_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_business_offset/models/account_business_offset.py:820 | Trường move_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_business_offset/models/account_business_offset.py:821 | Trường move_name không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_business_offset/models/account_business_offset.py:822 | Trường date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_business_offset/models/account_business_offset.py:823 | Trường date_maturity không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_business_offset/models/account_business_offset.py:824 | Trường partner_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_business_offset/models/account_business_offset.py:825 | Trường amount_residual không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_business_offset/models/account_business_offset.py:826 | Trường amount_to_reconcile không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_business_offset/models/account_business_offset.py:827 | Trường company_currency_id không có trên view nào đã quét |
