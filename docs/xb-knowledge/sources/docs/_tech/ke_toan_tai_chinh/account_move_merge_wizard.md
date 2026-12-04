# Hồ sơ kỹ thuật: `account.move.merge.wizard`

Mô tả: Merge Invoice Wizard  
Loại: transient  
Thuộc tính: _description=Merge Invoice Wizard

## Số liệu

- Trường: 5 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 5 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account | Tùy chỉnh Xboss | define | wizard/account_move_merge_wizard.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Keep references from original invoices | `keep_references` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_account:9 | - |
| Invoice Date | `date_invoice` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_account:10 | - |
| - | `error_message` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_account:11 | - |
| Destination Invoice | `dest_move_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.move | xb_account:12 | - |
| Source Journal Entries | `move_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.move | xb_account:13 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `dest_move_id` | default_get | - | xb_account |
| `error_message` | default_get | - | xb_account |
| `keep_references` | field_default | True | xb_account |
| `move_ids` | default_get | - | xb_account |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Merge Invoices | `action_merge_invoices` | object | error_message | - | - | xb_account |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_error`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | wizard/account_move_merge_wizard.py:52 | Không | - | - | - | - | - | - | gọi _get_not_mergeable_invoices_message |

### `_get_message_merge_draft_invoices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | wizard/account_move_merge_wizard.py:32 | Không | - | - | - | - | - | - | - |

### `_get_not_mergeable_invoices_message`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | wizard/account_move_merge_wizard.py:36 | Không | - | - | - | - | - | - | gọi _get_message_merge_draft_invoices |

### `action_merge_invoices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | wizard/account_move_merge_wizard.py:68 | Không | - | domain | - | - | - | - | - |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | wizard/account_move_merge_wizard.py:16 | Có | 0/4 | dest_move_id, error_message, move_ids | - | - | - | - | gọi _check_error |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_view_account_move_merge_wizard | Merge Invoices | form | - | - | xb_account |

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
| `base.group_user` | RWCD | xb_account |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Merge Invoices

- Điểm vào: Merge Invoices (hàm action_merge_invoices)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account (wizard/account_move_merge_wizard.py:68), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
