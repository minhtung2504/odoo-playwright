# Hồ sơ kỹ thuật: `hr.work.entry.log.batch`

Mô tả: Work Log Batch  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Work Log Batch, _order=start_date desc, department_id

## Số liệu

- Trường: 17 (Xboss 17, chuẩn bị sửa 0)
- Hàm: 22 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 7 (Xboss 7); báo cáo 0; cron 4; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 5, 'Thấp': 5, 'Thông tin': 4}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| cc1_hr_work_entry | Tùy chỉnh Xboss | define | models/work_entry_log_batch.py:11 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_name` (lưu) | - | cc1_hr_work_entry:17 | - |
| State | `state` | Selection | Tùy chỉnh Xboss | True | - | draft | - | `draft` = Draft; `verify` = Verified; `validated` = Validated; `canceled` = Canceled | cc1_hr_work_entry:18 | - |
| Start Date | `start_date` | Date | Tùy chỉnh Xboss | True | - | lambda self: fields.Date.to_string(date.today().replace(day=1)) | - | - | cc1_hr_work_entry:23 | - |
| End Date | `end_date` | Date | Tùy chỉnh Xboss | True | False | - | compute `_compute_end_date` (lưu) | - | cc1_hr_work_entry:24 | - |
| Department | `department_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.department | cc1_hr_work_entry:25 | - |
| Department Manager | `department_manager_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `department_id.manager_id` | hr.employee | cc1_hr_work_entry:26 | - |
| Work Logs | `work_entry_log_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.work.entry.log | cc1_hr_work_entry:27 | - |
| - | `work_entry_logs_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_work_entry_logs_count` | - | cc1_hr_work_entry:28 | - |
| - | `work_entries_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_work_entries_count` | - | cc1_hr_work_entry:29 | - |
| Auto Create | `auto_create_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | work.sheet.auto.create | cc1_hr_work_entry:30 | - |
| Closing Date | `closing_date` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_closing_date` (lưu) | - | cc1_hr_work_entry:31 | - |
| Confirmation Email Sent to Manager | `confirmation_email_sent_to_manager` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | cc1_hr_work_entry:32 | - |
| Confirmation Email Sent to Employee | `confirmation_email_sent_to_employee` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | cc1_hr_work_entry:33 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company | - | res.company | cc1_hr_work_entry:34 | - |
| Confirm Date | `confirm_date` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hr_work_entry:36 | - |
| Confirm User | `confirm_uid` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | cc1_hr_work_entry:37 | - |
| Last reminder | `last_reminder` | Date | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hr_work_entry:39 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `closing_date` | compute | ['end_date', 'auto_create_id'] | cc1_hr_work_entry |
| `company_id` | field_default | lambda self: self.env.company | cc1_hr_work_entry |
| `confirmation_email_sent_to_employee` | field_default | - | cc1_hr_work_entry |
| `confirmation_email_sent_to_manager` | field_default | - | cc1_hr_work_entry |
| `department_manager_id` | related | department_id.manager_id | - |
| `end_date` | compute | ['start_date'] | cc1_hr_work_entry |
| `name` | compute | ['start_date'] | cc1_hr_work_entry |
| `start_date` | field_default | lambda self: fields.Date.to_string(date.today().replace(day=1)) | cc1_hr_work_entry |
| `state` | field_default | draft | cc1_hr_work_entry |
| `work_entries_count` | compute | ['work_entry_log_ids.work_entry_ids'] | cc1_hr_work_entry |
| `work_entry_logs_count` | compute | ['work_entry_log_ids'] | cc1_hr_work_entry |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_name` | Có | start_date | cc1_hr_work_entry/models/work_entry_log_batch.py:76 |
| `end_date` | `_compute_end_date` | Có | start_date | cc1_hr_work_entry/models/work_entry_log_batch.py:70 |
| `work_entry_logs_count` | `_compute_work_entry_logs_count` | Không | work_entry_log_ids | cc1_hr_work_entry/models/work_entry_log_batch.py:83 |
| `work_entries_count` | `_compute_work_entries_count` | Không | work_entry_log_ids.work_entry_ids | cc1_hr_work_entry/models/work_entry_log_batch.py:88 |
| `closing_date` | `_compute_closing_date` | Có | end_date, auto_create_id | cc1_hr_work_entry/models/work_entry_log_batch.py:93 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_start_date_end_date` | start_date, end_date | You already have a work log batch for %s department from %s to %s.; You already have a work log batch for %s company from %s to %s. | cc1_hr_work_entry/models/work_entry_log_batch.py:46 |
| SQL `start_date_end_date_check` | CHECK(start_date <= end_date) | The start date must be before the end date. | cc1_hr_work_entry/models/work_entry_log_batch.py:11 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Generate Work Logs | `cc1_hr_work_entry.action_hr_work_entry_log_generate` | action | state != 'draft' or work_entry_logs_count > 0 | - | - | cc1_hr_work_entry |
| Generate Work Logs | `cc1_hr_work_entry.action_hr_work_entry_log_generate` | action | state != 'draft' or not work_entry_logs_count | - | - | cc1_hr_work_entry |
| Lock | `action_confirm` | object | state != 'draft' | - | - | cc1_hr_work_entry |
| Validate | `action_validate` | object | state != 'verify' | - | - | cc1_hr_work_entry |
| Cancel | `action_cancel` | object | state not in ('verify', 'validated') | - | - | cc1_hr_work_entry |
| Set to Draft | `action_draft` | object | state != 'canceled' | - | - | cc1_hr_work_entry |
| - | `action_open_work_entries` | object | - | - | - | cc1_hr_work_entry |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_start_date_end_date`
Decorator: `api.constrains('start_date', 'end_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log_batch.py:46 | Không | - | - | - | - | - | You already have a work log batch for %s department from %s to %s.; You already have a work log batch for %s company from %s to %s. | - |

### `_compute_closing_date`
Decorator: `api.depends('end_date', 'auto_create_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log_batch.py:93 | Không | - | closing_date | - | - | - | - | - |

### `_compute_end_date`
Decorator: `api.depends('start_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log_batch.py:70 | Không | - | end_date | - | - | - | - | - |

### `_compute_name`
Decorator: `api.depends('start_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log_batch.py:76 | Không | - | name | - | - | - | - | - |

### `_compute_work_entries_count`
Decorator: `api.depends('work_entry_log_ids.work_entry_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log_batch.py:88 | Không | - | work_entries_count | - | - | - | - | - |

### `_compute_work_entry_logs_count`
Decorator: `api.depends('work_entry_log_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log_batch.py:83 | Không | - | work_entry_logs_count | - | - | - | - | - |

### `_cron_compute_work_entry`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log_batch.py:267 | Không | - | - | - | - | - | - | - |

### `_cron_send_confirmation_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log_batch.py:176 | Không | - | - | - | - | - | - | ref cc1_hr_work_entry.ir_cron_work_sheet_send_mail |

### `_cron_send_employee_reminder_mail`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log_batch.py:243 | Không | - | - | - | - | - | - | - |

### `_cron_validation`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log_batch.py:273 | Không | - | - | - | - | - | - | activity_schedule |

### `_do_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log_batch.py:120 | Không | - | state | - | - | - | - | - |

### `_generate_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log_batch.py:140 | Không | - | - | - | - | - | - | - |

### `_send_confirmation_email_to_employee`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log_batch.py:166 | Không | - | confirmation_email_sent_to_employee | - | - | - | - | - |

### `_send_confirmation_email_to_manager`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log_batch.py:153 | Không | - | confirmation_email_sent_to_manager, last_reminder | - | - | - | - | message_post,send_mail |

### `_send_employee_reminder_mail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log_batch.py:237 | Không | - | - | - | - | - | - | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log_batch.py:125 | Không | - | - | - | - | - | - | gọi _do_cancel |

### `action_check_undefined_slots`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log_batch.py:137 | Không | - | - | - | - | - | - | - |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log_batch.py:108 | Không | - | confirm_date, confirm_uid, state | - | - | - | You cannot confirm the batch before the closing date. | - |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log_batch.py:133 | Không | - | state | - | - | - | - | - |

### `action_open_work_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log_batch.py:145 | Không | - | - | - | - | - | - | - |

### `action_open_work_entry_logs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log_batch.py:97 | Không | - | - | - | - | - | - | mở hr.work.entry.log |

### `action_validate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_work_entry | Tùy chỉnh Xboss | models/work_entry_log_batch.py:129 | Không | - | state | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_hr_work_entry_log_batch | Work Logs Batches | tree,kanban,form | - | - | cc1_hr_work_entry |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_hr_work_entry_log_batch | Work Logs Batches | xb_hr_work_entry_contract.menu_hr_payroll_work_entries_root | - | cc1_hr_work_entry |

## Báo cáo in

không có

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| ir_cron_work_sheet_send_mail | Work Sheet Send Mail | 1 days | True | model._cron_send_confirmation_email() | cc1_hr_work_entry |
| ir_cron_work_sheet_send_employee_reminder_email | Work Log Send Employee Reminder Email (Weekly) | 7 days | True | model._cron_send_employee_reminder_mail() | cc1_hr_work_entry |
| ir_cron_work_sheet_compute_work_entry | Work Sheet: Compute Work Entry | 1 days | True | model._cron_compute_work_entry() | cc1_hr_work_entry |
| ir_cron_work_sheet_validation | Work Sheet: Validation | 1 days | True | model._cron_validation() | cc1_hr_work_entry |

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_hr_work_entry_log_batch_run_generate | Generate Work Logs | code | model_hr_work_entry_log_batch | cc1_hr_work_entry |

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| email_template_work_entry_log_batch_confirmation | Biểu mẫu - Gửi email xác nhận bảng công | Xác nhận bảng công từ ngày {{ format_date(object.start_date) }} đến ngày {{ format_date(object.end_date) }} | {{ object.department_manager_id.work_email }} | - | cc1_hr_work_entry |
| email_template_work_entry_log_batch_confirmation_v2 | Email gửi Trưởng Phòng Ban kiểm tra xác nhận bảng công | Thông báo kiểm tra và xác nhận bảng công tháng {{ object.start_date.strftime('%m') }} | {{ object.department_manager_id.work_email }} | - | cc1_hr_work_entry |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| work_entry_log_batch_company_rule | Work Log Batch: multi-company rule | [('company_id', 'in', company_ids)] | - | - | cc1_hr_work_entry |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `hr.group_hr_user` | RWCD | cc1_hr_work_entry |
| `hr.group_hr_manager` | RWCD | cc1_hr_work_entry |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `hr.group_hr_user` | Officer: Manage all employees | base.group_user |
| `hr.group_hr_manager` | Administrator | group_hr_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| env_ref | Trung bình | cc1_hr_work_entry/models/work_entry_log_batch.py:176 _cron_send_confirmation_email | Tham chiếu cứng: cc1_hr_work_entry.ir_cron_work_sheet_send_mail |
| sensitive_button_no_group | Trung bình | cc1_hr_work_entry/views/work_entry_log_batch_views.xml hr_work_entry_log_batch_form | Nút Lock (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | cc1_hr_work_entry/views/work_entry_log_batch_views.xml hr_work_entry_log_batch_form | Nút Validate (action_validate) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | cc1_hr_work_entry/views/work_entry_log_batch_views.xml hr_work_entry_log_batch_form | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | cc1_hr_work_entry/views/work_entry_log_batch_views.xml hr_work_entry_log_batch_form | Nút Set to Draft (action_draft) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | cc1_hr_work_entry/models/work_entry_log_batch.py:32 | Trường confirmation_email_sent_to_manager không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_work_entry/models/work_entry_log_batch.py:33 | Trường confirmation_email_sent_to_employee không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_work_entry/models/work_entry_log_batch.py:36 | Trường confirm_date không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_work_entry/models/work_entry_log_batch.py:37 | Trường confirm_uid không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_work_entry/models/work_entry_log_batch.py:39 | Trường last_reminder không có trên view nào đã quét |
| cron | Thông tin | cc1_hr_work_entry/data/ir_cron_data.xml | Cron Work Sheet Send Mail (1 days) |
| cron | Thông tin | cc1_hr_work_entry/data/ir_cron_data.xml | Cron Work Log Send Employee Reminder Email (Weekly) (7 days) |
| cron | Thông tin | cc1_hr_work_entry/data/ir_cron_data.xml | Cron Work Sheet: Compute Work Entry (1 days) |
| cron | Thông tin | cc1_hr_work_entry/data/ir_cron_data.xml | Cron Work Sheet: Validation (1 days) |
