# Hồ sơ kỹ thuật: `account.auto.transfer.model`

Mô tả: Account Automatic Transfer Model  
Loại: model  
Kế thừa: `mail.thread`  
Thuộc tính: _order=sequence, id, _check_company_auto=True, _description=Account Automatic Transfer Model

## Số liệu

- Trường: 16 (Xboss 16, chuẩn bị sửa 0)
- Hàm: 19 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 4 (Xboss 4); báo cáo 0; cron 1; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 4, 'Thông tin': 1}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_auto_transfer | Tùy chỉnh Xboss | define | models/account_auto_transfer_model.py:8 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `sequence` | Integer | Tùy chỉnh Xboss | - | - | 10 | - | - | xb_account_auto_transfer:20 | - |
| - | `name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_auto_transfer:21 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | True | True | disabled | - | `disabled` = Disabled; `activated` = Activated | xb_account_auto_transfer:22 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_company_id` (lưu) | res.company | xb_account_auto_transfer:26 | - |
| Start Date | `date_start` | Date | Tùy chỉnh Xboss | True | - | _default_date_start | - | - | xb_account_auto_transfer:29 | - |
| Stop Date | `date_end` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_auto_transfer:32 | - |
| Frequency | `frequency` | Selection | Tùy chỉnh Xboss | True | - | month | - | `month` = Monthly; `quarter` = Quarterly; `year` = Yearly | xb_account_auto_transfer:33 | - |
| Destination Journal | `journal_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | account.journal | xb_account_auto_transfer:41 | - |
| Transfer Model Source Account Lines | `src_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.auto.transfer.model.src.line | xb_account_auto_transfer:46 | - |
| Origin Accounts | `src_account_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_src_account_ids` | account.account | xb_account_auto_transfer:50 | - |
| Transfer Model Lines | `dest_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.auto.transfer.model.dest.line | xb_account_auto_transfer:55 | - |
| Destination Accounts | `dest_account_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_dest_account_ids` (lưu) | account.account | xb_account_auto_transfer:59 | - |
| - | `total_transfer_percentage` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_total_transfer_percentage` (lưu) | - | xb_account_auto_transfer:64 | - |
| Transfer Entries | `move_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | account.move | xb_account_auto_transfer:67 | - |
| Journal Entries Count | `move_ids_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_move_ids_count` | - | xb_account_auto_transfer:68 | - |
| Forward Method | `forward_type` | Selection | Tùy chỉnh Xboss | True | - | auto | - | `auto` = Auto; `cr_db` = Credit -> Debit; `db_cr` = Debit -> Credit | xb_account_auto_transfer:69 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `auto_transfer_model_id` | button_context | id | xb_account_auto_transfer xb_account_auto_transfer.action_view_generated_transfer |
| `company_id` | compute | ['journal_id'] | xb_account_auto_transfer |
| `date_start` | field_default | _default_date_start | xb_account_auto_transfer |
| `dest_account_ids` | compute | ['dest_line_ids.account_id'] | xb_account_auto_transfer |
| `forward_type` | field_default | auto | xb_account_auto_transfer |
| `frequency` | field_default | month | xb_account_auto_transfer |
| `move_ids_count` | compute | ['move_ids'] | xb_account_auto_transfer |
| `sequence` | field_default | 10 | xb_account_auto_transfer |
| `src_account_ids` | compute | ['src_line_ids.account_prefix'] | xb_account_auto_transfer |
| `state` | field_default | disabled | xb_account_auto_transfer |
| `total_transfer_percentage` | compute | ['dest_line_ids.percentage'] | xb_account_auto_transfer |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `company_id` | `_compute_company_id` | Có | journal_id | xb_account_auto_transfer/models/account_auto_transfer_model.py:91 |
| `src_account_ids` | `_compute_src_account_ids` | Không | src_line_ids.account_prefix | xb_account_auto_transfer/models/account_auto_transfer_model.py:96 |
| `dest_account_ids` | `_compute_dest_account_ids` | Có | dest_line_ids.account_id | xb_account_auto_transfer/models/account_auto_transfer_model.py:101 |
| `total_transfer_percentage` | `_compute_total_transfer_percentage` | Có | dest_line_ids.percentage | xb_account_auto_transfer/models/account_auto_transfer_model.py:106 |
| `move_ids_count` | `_compute_move_ids_count` | Không | move_ids | xb_account_auto_transfer/models/account_auto_transfer_model.py:111 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_src_line_ids` | src_line_ids | The line '%s' of the transfer model '%s' contains the account '%s' which is already defined by another line. | xb_account_auto_transfer/models/account_auto_transfer_model.py:123 |
| `_check_dest_line_ids` | dest_line_ids | The line '%s' of the transfer model '%s' contains the account '%s' which is already defined by another line. | xb_account_auto_transfer/models/account_auto_transfer_model.py:136 |
| `_check_total_transfer_percentage` | total_transfer_percentage | The total percentage must not be greater than 100% | xb_account_auto_transfer/models/account_auto_transfer_model.py:148 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Activate | `action_activate` | object | (state == 'activated') or ( not id ) | - | - | xb_account_auto_transfer |
| Perform Transfer | `action_perform_transfer` | object | (state != 'activated') or (not id) | - | - | xb_account_auto_transfer |
| Deactivate | `action_disable` | object | (state != 'activated') or (not id) | - | - | xb_account_auto_transfer |
| - | `xb_account_auto_transfer.action_view_generated_transfer` | action | - | - | - | xb_account_auto_transfer |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_dest_line_ids`
Decorator: `api.constrains('dest_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model.py:136 | Không | - | - | - | - | - | The line '%s' of the transfer model '%s' contains the account '%s' which is already defined by another line. | - |

### `_check_src_line_ids`
Decorator: `api.constrains('src_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model.py:123 | Không | - | - | - | - | - | The line '%s' of the transfer model '%s' contains the account '%s' which is already defined by another line. | - |

### `_check_total_transfer_percentage`
Decorator: `api.constrains('total_transfer_percentage')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model.py:148 | Không | - | - | - | - | - | The total percentage must not be greater than 100% | - |

### `_compute_company_id`
Decorator: `api.depends('journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model.py:91 | Không | - | company_id | - | - | - | - | - |

### `_compute_dest_account_ids`
Decorator: `api.depends('dest_line_ids.account_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model.py:101 | Không | - | dest_account_ids | - | - | - | - | - |

### `_compute_move_ids_count`
Decorator: `api.depends('move_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model.py:111 | Không | - | move_ids_count | - | - | - | - | - |

### `_compute_src_account_ids`
Decorator: `api.depends('src_line_ids.account_prefix')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model.py:96 | Không | - | src_account_ids | - | - | - | - | - |

### `_compute_total_transfer_percentage`
Decorator: `api.depends('dest_line_ids.percentage')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model.py:106 | Không | - | total_transfer_percentage | - | - | - | - | - |

### `_cron_auto_transfer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model.py:366 | Không | - | - | - | - | - | - | message_post; gọi _prepare_cron_domain |

### `_default_date_start`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model.py:16 | Không | - | - | - | - | - | - | - |

### `_perform_transfer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model.py:210 | Không | - | - | tạo account.move | - | - | - | gọi _period_iter,_prepare_account_move_vals |

### `_period_iter`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model.py:171 | Không | - | - | - | - | - | - | - |

### `_prepare_account_move_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model.py:191 | Không | - | - | - | - | - | - | - |

### `_prepare_cron_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model.py:363 | Không | - | - | - | - | - | - | - |

### `_prepare_transfer_move_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model.py:156 | Không | - | - | - | - | - | - | - |

### `_search_src_account_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model.py:153 | Không | - | - | - | - | - | - | - |

### `action_activate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model.py:168 | Không | - | state | - | - | - | - | - |

### `action_disable`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model.py:165 | Không | - | state | - | - | - | - | - |

### `action_perform_transfer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model.py:360 | Không | - | - | - | - | - | - | gọi _perform_transfer |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_window_account_auto_transfer_model | Automatic Transfer Model | tree,form | - | {'search_default_ftr_this_year':1} | xb_account_auto_transfer |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_auto_transfer_model | Automatic Transfer Models | account.menu_finance_entries_management | - | xb_account_auto_transfer |

## Báo cáo in

không có

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| ir_cron_run_transfer_models | Perform Automatic Transfer | 1 days | - | model._cron_auto_transfer() | xb_account_auto_transfer |

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_server_account_auto_transfer_model | Perform Transfers | code | model_account_auto_transfer_model | xb_account_auto_transfer |

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| account_auto_transfer_model_comp_rule | Account Automatic Transfer Model multi-company | [('company_id', 'in', company_ids)] | - | - | xb_account_auto_transfer |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `account.group_account_user` | RWCD | xb_account_auto_transfer |
| `account.group_account_readonly` | R--- | xb_account_auto_transfer |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_readonly` | Show Accounting Features - Readonly | base.group_user |
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |
| `xb_account_accountant.account.group_account_readonly` | Auditor - Readonly | - |
| `xb_account_accountant.account.group_account_user` | Accountant | account.group_account_readonly |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_account_auto_transfer/models/account_auto_transfer_model.py:50 | Trường src_account_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_auto_transfer/models/account_auto_transfer_model.py:59 | Trường dest_account_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_auto_transfer/models/account_auto_transfer_model.py:64 | Trường total_transfer_percentage không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_auto_transfer/models/account_auto_transfer_model.py:67 | Trường move_ids không có trên view nào đã quét |
| cron | Thông tin | xb_account_auto_transfer/data/scheduler_data.xml | Cron Perform Automatic Transfer (1 days) |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Perform Transfer

- Điểm vào: Perform Transfer (hàm action_perform_transfer)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_auto_transfer (models/account_auto_transfer_model.py:360), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _perform_transfer
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Deactivate

- Điểm vào: Deactivate (hàm action_disable)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_auto_transfer (models/account_auto_transfer_model.py:165), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Activate

- Điểm vào: Activate (hàm action_activate)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_auto_transfer (models/account_auto_transfer_model.py:168), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
