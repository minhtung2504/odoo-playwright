# Hồ sơ kỹ thuật: `employee.advance.reconcile.batch`

Mô tả: Employee Advance Reconcile Batch  
Loại: transient  
Thuộc tính: _description=Employee Advance Reconcile Batch

## Số liệu

- Trường: 4 (Xboss 4, chuẩn bị sửa 0)
- Hàm: 4 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_employee_advance | Tùy chỉnh Xboss | define | wizards/employee_advance_reconcile_batch.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Date | `date` | Date | Tùy chỉnh Xboss | True | - | fields.Date.today | - | - | xb_hr_employee_advance:16 | - |
| Employee Advance Journal | `journal_id` | Many2one | Tùy chỉnh Xboss | True | - | _default_journal_id | - | account.journal | xb_hr_employee_advance:17 | - |
| Employee Domain | `employee_domain_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_employee_domain_ids` | hr.employee | xb_hr_employee_advance:19 | - |
| Employees | `employee_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.employee | xb_hr_employee_advance:21 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `date` | field_default | fields.Date.today | xb_hr_employee_advance |
| `employee_domain_ids` | compute | ['journal_id', 'date'] | xb_hr_employee_advance |
| `journal_id` | field_default | _default_journal_id | xb_hr_employee_advance |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `employee_domain_ids` | `_compute_employee_domain_ids` | Không | journal_id, date | xb_hr_employee_advance/wizards/employee_advance_reconcile_batch.py:24 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Generate | `action_create` | object | - | - | - | xb_hr_employee_advance |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_employee_domain_ids`
Decorator: `api.depends('journal_id', 'date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | wizards/employee_advance_reconcile_batch.py:24 | Không | - | employee_domain_ids | - | - | - | - | - |

### `_default_journal_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | wizards/employee_advance_reconcile_batch.py:9 | Không | - | - | - | - | - | - | - |

### `_filter_employee_for_reconcile`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | wizards/employee_advance_reconcile_batch.py:37 | Không | - | - | - | - | - | - | - |

### `action_create`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | wizards/employee_advance_reconcile_batch.py:53 | Không | - | - | tạo employee.advance.reconcile | - | - | - | gọi _filter_employee_for_reconcile |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| employee_advance_reconcile_batch_action | Reconcile Batches | tree,form | - | - | xb_hr_employee_advance |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| employee_advance_reconcile_batch_menu | - | employee_advance_menu_accounting | account.group_account_user,xb_hr_employee_advance.group_employee_advance_user | xb_hr_employee_advance |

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
| `group_employee_advance_user` | RWC- | xb_hr_employee_advance |
| `account.group_account_user` | RWC- | xb_hr_employee_advance |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |
| `xb_account_accountant.account.group_account_user` | Accountant | account.group_account_readonly |
| `xb_hr_employee_advance.group_employee_advance_user` | User | base.group_user |
