# Hồ sơ kỹ thuật: `account.reconcile.abstract`

Mô tả: Account Reconcile Abstract  
Loại: abstract  
Thuộc tính: _description=Account Reconcile Abstract

## Số liệu

- Trường: 21 (Xboss 21, chuẩn bị sửa 0)
- Hàm: 14 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 21, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_reconciliation | Tùy chỉnh Xboss | define | models/account_reconcile_abstract.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `reconcile_lines_widget` | Json | Tùy chỉnh Xboss | - | - | - | compute `_compute_reconcile_lines_widget` | - | xb_account_reconciliation:8 | - |
| - | `reconcile_lines_widget_info` | Json | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reconciliation:11 | - |
| - | `add_account_move_line_id` | Many2one | Tùy chỉnh Xboss | - | - | False | - | account.move.line | xb_account_reconciliation:12 | - |
| - | `manual_reference` | Char | Tùy chỉnh Xboss | - | - | False | - | - | xb_account_reconciliation:14 | - |
| - | `manual_delete` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_account_reconciliation:15 | - |
| - | `manual_line_id` | Many2one | Tùy chỉnh Xboss | - | - | False | - | account.move.line | xb_account_reconciliation:16 | - |
| - | `manual_kind` | Char | Tùy chỉnh Xboss | - | - | False | - | - | xb_account_reconciliation:17 | - |
| - | `manual_account_id` | Many2one | Tùy chỉnh Xboss | - | - | False | - | account.account | xb_account_reconciliation:18 | - |
| - | `manual_partner_id` | Many2one | Tùy chỉnh Xboss | - | - | False | - | res.partner | xb_account_reconciliation:19 | - |
| - | `manual_analytic_distribution` | Json | Tùy chỉnh Xboss | - | - | False | - | - | xb_account_reconciliation:20 | - |
| - | `manual_model_id` | Many2one | Tùy chỉnh Xboss | - | - | False | - | account.reconcile.model | xb_account_reconciliation:21 | - |
| Manual Journal | `manual_journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | xb_account_reconciliation:23 | - |
| - | `manual_name` | Char | Tùy chỉnh Xboss | - | - | False | - | - | xb_account_reconciliation:24 | - |
| - | `manual_currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.currency | xb_account_reconciliation:25 | - |
| - | `manual_amount` | Monetary | Tùy chỉnh Xboss | - | - | False | - | - | xb_account_reconciliation:26 | - |
| - | `manual_original_currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.currency | xb_account_reconciliation:27 | - |
| - | `manual_original_amount` | Monetary | Tùy chỉnh Xboss | - | True | False | - | - | xb_account_reconciliation:28 | - |
| - | `manual_move_type` | Selection | Tùy chỉnh Xboss | - | True | False | - | `lambda r: r.env['account.move']._fields['move_type'].selection` | xb_account_reconciliation:29 | - |
| - | `manual_move_id` | Many2one | Tùy chỉnh Xboss | - | True | False | - | account.move | xb_account_reconciliation:31 | - |
| - | `can_reconcile` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_can_reconcile` | - | xb_account_reconciliation:32 | - |
| Can edit | `can_edit` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_account_reconciliation:34 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `add_account_move_line_id` | field_default | - | xb_account_reconciliation |
| `can_edit` | field_default | - | xb_account_reconciliation |
| `can_reconcile` | compute | ['reconcile_lines_widget'] | xb_account_reconciliation |
| `manual_account_id` | field_default | - | xb_account_reconciliation |
| `manual_amount` | field_default | - | xb_account_reconciliation |
| `manual_analytic_distribution` | field_default | - | xb_account_reconciliation |
| `manual_delete` | field_default | - | xb_account_reconciliation |
| `manual_kind` | field_default | - | xb_account_reconciliation |
| `manual_line_id` | field_default | - | xb_account_reconciliation |
| `manual_model_id` | field_default | - | xb_account_reconciliation |
| `manual_move_id` | field_default | - | xb_account_reconciliation |
| `manual_move_type` | field_default | - | xb_account_reconciliation |
| `manual_name` | field_default | - | xb_account_reconciliation |
| `manual_original_amount` | field_default | - | xb_account_reconciliation |
| `manual_partner_id` | field_default | - | xb_account_reconciliation |
| `manual_reference` | field_default | - | xb_account_reconciliation |
| `reconcile_lines_widget` | compute | ['reconcile_lines_widget_info'] | xb_account_reconciliation |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `reconcile_lines_widget` | `_compute_reconcile_lines_widget` | Không | reconcile_lines_widget_info | xb_account_reconciliation/models/account_reconcile_abstract.py:37 |
| `can_reconcile` | `_compute_can_reconcile` | Không | reconcile_lines_widget | xb_account_reconciliation/models/account_reconcile_abstract.py:50 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_clear_reconcile_lines_widget_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_abstract.py:70 | Không | - | reconcile_lines_widget_info | - | - | - | - | - |

### `_compute_can_reconcile`
Decorator: `api.depends('reconcile_lines_widget')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_abstract.py:50 | Không | - | can_reconcile | - | - | - | - | - |

### `_compute_reconcile_lines_widget`
Decorator: `api.depends('reconcile_lines_widget_info')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_abstract.py:37 | Không | - | reconcile_lines_widget | - | - | - | - | gọi _get_move_lines_data,_get_reconcile_lines_widget_data |

### `_get_move_lines_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_abstract.py:56 | Không | - | - | - | - | - | - | - |

### `_get_reconcile_lines_widget_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_abstract.py:59 | Không | - | - | - | - | - | - | - |

### `_inverse_reconcile_lines_widget`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_abstract.py:45 | Không | - | reconcile_lines_widget_info | - | - | - | - | - |

### `_prepare_account_move_line_auxiliary_widget_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_abstract.py:75 | Không | - | - | - | - | - | - | - |

### `_remove_invalid_fields`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_abstract.py:98 | Không | - | - | - | - | - | - | - |

### `action_manual_reference_full_paid`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_abstract.py:123 | Không | - | - | - | - | - | - | - |

### `action_open_account_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_abstract.py:111 | Không | - | - | - | - | - | - | mở account.move |

### `action_set_as_checked`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_abstract.py:132 | Không | - | - | - | - | - | - | - |

### `action_to_check`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_abstract.py:129 | Không | - | - | - | - | - | - | - |

### `action_validate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_abstract.py:126 | Không | - | - | - | - | - | - | - |

### `save`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_abstract.py:135 | Không | - | - | - | - | - | - | mở ir.actions.act_window_close |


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

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_account_reconciliation/models/account_reconcile_abstract.py:8 | Trường reconcile_lines_widget không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation/models/account_reconcile_abstract.py:11 | Trường reconcile_lines_widget_info không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation/models/account_reconcile_abstract.py:12 | Trường add_account_move_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation/models/account_reconcile_abstract.py:14 | Trường manual_reference không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation/models/account_reconcile_abstract.py:15 | Trường manual_delete không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation/models/account_reconcile_abstract.py:16 | Trường manual_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation/models/account_reconcile_abstract.py:17 | Trường manual_kind không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation/models/account_reconcile_abstract.py:18 | Trường manual_account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation/models/account_reconcile_abstract.py:19 | Trường manual_partner_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation/models/account_reconcile_abstract.py:20 | Trường manual_analytic_distribution không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation/models/account_reconcile_abstract.py:21 | Trường manual_model_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation/models/account_reconcile_abstract.py:23 | Trường manual_journal_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation/models/account_reconcile_abstract.py:24 | Trường manual_name không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation/models/account_reconcile_abstract.py:25 | Trường manual_currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation/models/account_reconcile_abstract.py:26 | Trường manual_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation/models/account_reconcile_abstract.py:27 | Trường manual_original_currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation/models/account_reconcile_abstract.py:28 | Trường manual_original_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation/models/account_reconcile_abstract.py:29 | Trường manual_move_type không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation/models/account_reconcile_abstract.py:31 | Trường manual_move_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation/models/account_reconcile_abstract.py:32 | Trường can_reconcile không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation/models/account_reconcile_abstract.py:34 | Trường can_edit không có trên view nào đã quét |
