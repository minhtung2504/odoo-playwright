# Hồ sơ kỹ thuật: `hr.reclassify.employee`

Mô tả: Reclassify Employee  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Reclassify Employee, _rec_name=name, _check_company_auto=True, _order=is_expired ASC, mode DESC, effective_date DESC

## Số liệu

- Trường: 42 (Xboss 42, chuẩn bị sửa 0)
- Hàm: 23 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 8 (Xboss 8); báo cáo 1; cron 2; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 7, 'Thấp': 2, 'Thông tin': 2}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_reclassify | Tùy chỉnh Xboss | define | models/hr_reclassify_employee.py:8 |
| cc1_hr_reclassify | Tùy chỉnh Xboss | extend | models/hr_reclassify_employee.py:4 |
| xb_hr_reclassify_report | Tùy chỉnh Xboss | extend | models/reclassify.py:5 |
| xb_hr_reclassify_contract_appendix | Tùy chỉnh Xboss | extend | models/hr_reclassify_employee.py:6 |
| cc1_hcm | Tùy chỉnh Xboss | extend | models/hr_reclassify_employee.py:9 |
| cc1_project_task_template | Tùy chỉnh Xboss | extend | models/hr_reclassify_employee.py:6 |
| cc1_hcm_recruitment | Tùy chỉnh Xboss | extend | models/hr_reclassify_employee.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.employee | xb_hr_reclassify:16 | - |
| Decision date | `start_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_reclassify:18 | - |
| Effective date | `effective_date` | Date | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_reclassify:19 | - |
| Expired date | `end_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_reclassify:20 | - |
| Reason | `reason_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.reclassify.reason | xb_hr_reclassify:21 | - |
| Note | `note` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_reclassify:22 | - |
| Decision Number | `decision_number` | Char | Tùy chỉnh Xboss | - | - | lambda self: self.env['ir.sequence'].next_by_code('reclassify.number') or '' | - | - | xb_hr_reclassify:24 | - |
| Reclassify Type | `reclassify_type_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.reclassify.type | xb_hr_reclassify:25 | - |
| - | `reclassify_type_option` | Selection | Tùy chỉnh Xboss | - | - | - | related `reclassify_type_id.option` | - | xb_hr_reclassify:26 | - |
| Adjustment | `adjustment` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_adjustment` | - | xb_hr_reclassify:27 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.company | - | res.company | xb_hr_reclassify:28 | - |
| Is Concurrent | `is_concurrent` | Boolean | Tùy chỉnh Xboss | - | - | - | related `reclassify_type_id.is_concurrent` | - | xb_hr_reclassify:31 | - |
| Decision Name | `name` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_name` (lưu) | - | xb_hr_reclassify:32 | cc1_hcm |
| Label Widget | `label_widget` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_label` | - | xb_hr_reclassify:33 | - |
| State | `state` | Selection | Tùy chỉnh Xboss | - | - | draft | - | `draft` = Draft; `submit` = Submit; `confirm` = Confirmed; `expire` = Expired; `cancel` = Cancel | xb_hr_reclassify:35 | - |
| Mode | `mode` | Selection | Tùy chỉnh Xboss | - | - | primary | - | `primary` = Primary; `concurrent` = Concurrent | xb_hr_reclassify:43 | - |
| Expired | `is_expired` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_hr_reclassify:47 | - |
| Work Address | `current_address_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_hr_reclassify:49 | - |
| Work Location | `current_work_location_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.work.location | xb_hr_reclassify:50 | - |
| Working Hours | `current_resource_calendar_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | resource.calendar | xb_hr_reclassify:52 | - |
| Annual Leave Days | `current_annual_leave_days` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_reclassify:53 | - |
| New Work Address | `address_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_hr_reclassify:55 | - |
| New Work Location | `work_location_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.work.location | xb_hr_reclassify:56 | - |
| New Working Hours | `resource_calendar_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | resource.calendar | xb_hr_reclassify:57 | - |
| New Annual Leave Days | `annual_leave_days` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_reclassify:58 | - |
| Department | `current_department_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.department | xb_hr_reclassify:60 | - |
| Job Position | `current_job_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.job | xb_hr_reclassify:61 | - |
| Job Level | `current_grade_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.employee.grade | xb_hr_reclassify:63 | - |
| Headcount Type | `current_headcount_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.role | xb_hr_reclassify:65 | - |
| Sub Jobs | `current_sub_job_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.job | xb_hr_reclassify:66 | - |
| New Department | `new_department_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.department | xb_hr_reclassify:72 | - |
| New Job | `new_job_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.job | xb_hr_reclassify:73 | - |
| New Level | `new_grade_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.employee.grade | xb_hr_reclassify:74 | - |
| New Headcount Type | `new_headcount_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.role | xb_hr_reclassify:76 | - |
| New Sub Job | `new_sub_job_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.job | xb_hr_reclassify:77 | - |
| Signer | `signer_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | cc1_hr_reclassify:7 | - |
| Authorized Signatory | `use_authorized_signatory` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hr_reclassify:8 | - |
| - | `show_job_info` | Boolean | Tùy chỉnh Xboss | - | - | - | related `reclassify_type_id.show_job_info` | - | cc1_hr_reclassify:10 | - |
| Attachments | `attachment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | ir.attachment | cc1_hr_reclassify:11 | - |
| Employee Option | `current_employee_option` | Selection | Tùy chỉnh Xboss | - | - | - | - | `EMPLOYEE_OPTIONS` | cc1_hcm:15 | - |
| New Employee Option | `employee_option` | Selection | Tùy chỉnh Xboss | - | - | - | - | `EMPLOYEE_OPTIONS` | cc1_hcm:16 | - |
| Applicant | `applicant_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.applicant | cc1_hcm_recruitment:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `address_id` | onchange | ['employee_id', 'default_employee_id', 'reclassify_default_new_datas'] | xb_hr_reclassify _onchange_current_employee_id |
| `adjustment` | compute | - | xb_hr_reclassify |
| `annual_leave_days` | onchange | ['employee_id', 'default_employee_id', 'reclassify_default_new_datas'] | xb_hr_reclassify _onchange_current_employee_id |
| `company_id` | field_default | lambda self: self.env.company | xb_hr_reclassify |
| `current_address_id` | onchange | ['employee_id', 'default_employee_id', 'reclassify_default_new_datas'] | xb_hr_reclassify _onchange_current_employee_id |
| `current_annual_leave_days` | onchange | ['employee_id', 'default_employee_id', 'reclassify_default_new_datas'] | xb_hr_reclassify _onchange_current_employee_id |
| `current_department_id` | onchange | ['employee_id', 'default_employee_id', 'reclassify_default_new_datas'] | xb_hr_reclassify _onchange_current_employee_id |
| `current_employee_option` | onchange | ['employee_id', 'end_date'] | cc1_hcm _onchange_current_employee_set_option |
| `current_grade_id` | onchange | ['employee_id', 'default_employee_id', 'reclassify_default_new_datas'] | xb_hr_reclassify _onchange_current_employee_id |
| `current_headcount_id` | onchange | ['employee_id', 'default_employee_id', 'reclassify_default_new_datas'] | xb_hr_reclassify _onchange_current_employee_id |
| `current_job_id` | onchange | ['employee_id', 'default_employee_id', 'reclassify_default_new_datas'] | xb_hr_reclassify _onchange_current_employee_id |
| `current_resource_calendar_id` | onchange | ['employee_id', 'default_employee_id', 'reclassify_default_new_datas'] | xb_hr_reclassify _onchange_current_employee_id |
| `decision_number` | field_default | lambda self: self.env['ir.sequence'].next_by_code('reclassify.number') or '' | xb_hr_reclassify |
| `employee_option` | onchange | ['employee_id', 'end_date'] | cc1_hcm _onchange_current_employee_set_option |
| `is_concurrent` | related | reclassify_type_id.is_concurrent | - |
| `is_expired` | field_default | - | xb_hr_reclassify |
| `label_widget` | compute | ['is_concurrent', 'new_job_id', 'effective_date', 'reclassify_type_id', 'end_date'] | xb_hr_reclassify |
| `mode` | field_default | primary | xb_hr_reclassify |
| `mode` | onchange | ['reclassify_type_id'] | xb_hr_reclassify _onchange_reclassify_type |
| `name` | compute | ['reclassify_type_id', 'employee_id'] | cc1_hcm |
| `new_department_id` | onchange | ['employee_id', 'default_employee_id', 'reclassify_default_new_datas'] | xb_hr_reclassify _onchange_current_employee_id |
| `new_grade_id` | onchange | ['employee_id', 'default_employee_id', 'reclassify_default_new_datas'] | xb_hr_reclassify _onchange_current_employee_id |
| `new_headcount_id` | onchange | ['employee_id', 'default_employee_id', 'reclassify_default_new_datas'] | xb_hr_reclassify _onchange_current_employee_id |
| `new_job_id` | onchange | ['employee_id', 'default_employee_id', 'reclassify_default_new_datas'] | xb_hr_reclassify _onchange_current_employee_id |
| `reclassify_type_id` | action_context | ref('cc1_hr_reclassify.hr_reclassify_type_reward_pa') | cc1_hr_reclassify hr_reclassify_reward_pa_action |
| `reclassify_type_option` | related | reclassify_type_id.option | - |
| `resource_calendar_id` | onchange | ['employee_id', 'default_employee_id', 'reclassify_default_new_datas'] | xb_hr_reclassify _onchange_current_employee_id |
| `show_job_info` | related | reclassify_type_id.show_job_info | - |
| `state` | field_default | draft | xb_hr_reclassify |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_current_employee_id` | employee_id, default_employee_id, reclassify_default_new_datas | address_id, annual_leave_days, current_address_id, current_annual_leave_days, current_department_id, current_grade_id, current_headcount_id, current_job_id, current_resource_calendar_id, new_departmen | xb_hr_reclassify/models/hr_reclassify_employee.py:81 |
| `_onchange_reclassify_type` | reclassify_type_id | mode | xb_hr_reclassify/models/hr_reclassify_employee.py:112 |
| `_onchange_current_employee_set_option` | employee_id, end_date | current_employee_option, employee_option | cc1_hcm/models/hr_reclassify_employee.py:19 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `adjustment` | `_compute_adjustment` | Không | - | xb_hr_reclassify/models/hr_reclassify_employee.py:250 |
| `name` | `_compute_name` | Có | reclassify_type_id, employee_id | cc1_hcm/models/hr_reclassify_employee.py:25 |
| `label_widget` | `_compute_label` | Không | is_concurrent, new_job_id, effective_date, reclassify_type_id, end_date | xb_hr_reclassify/models/hr_reclassify_employee.py:120 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_validity_effective_date_end_date` | effective_date, end_date | %s "Expired date" must be greater than "Effective date". | xb_hr_reclassify/models/hr_reclassify_employee.py:219 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirmed | `set_to_confirm` | object | state not in ('draft', 'submit') | - | - | xb_hr_reclassify |
| Submit | `set_to_submit` | object | state != 'draft' | - | - | xb_hr_reclassify |
| Set to expired | `set_to_expired` | object | is_concurrent == False or state != 'confirm' | - | - | xb_hr_reclassify |
| Set to Draft | `set_to_draft` | object | state not in ('submit', 'cancel') | - | - | xb_hr_reclassify |
| Cancel | `set_to_cancel` | object | state != 'confirm' | - | - | xb_hr_reclassify |
| - | `toogle` | button | - | - | - | xb_hr_reclassify |
| Apply | `apply_to_expired` | object | - | - | - | xb_hr_reclassify |
| Create Appendix | `create_appendix` | object | state not in ['submit', 'confirm'] or reclassify_type_option != 'reclassify' | - | - | xb_hr_reclassify_contract_appendix |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `set_to_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_reclassify | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:143 | Không | - | is_expired, resource_calendar_id, state | - | - | - | Decided not to change reclassify.; Expired date is set. Can't set to confirm. | gọi _track_change |
| 2 | cc1_hcm | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:30 | Có | 0/1 | date_end | - | - | - | - | message_post |
| 3 | cc1_project_task_template | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:44 | Có | 0/1 | - | - | - | - | - | gọi _create_task |

### `_get_create_appendix_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_reclassify_contract_appendix | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:9 | Không | - | - | - | - | - | - | - |
| 2 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:9 | Có | 0/2 | advantage_ids, probation_salary_percentage, wage, wage_on_signature | - | - | - | - | - |

### `create_appendix`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_reclassify_contract_appendix | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:18 | Không | - | create | - | - | 1 | A valid contract could not be found as the basis for the appendix. | gọi _get_create_appendix_data |
| 2 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:37 | Có | 1/4 | - | - | - | - | - | - |

### `_check_validity_effective_date_end_date`
Decorator: `api.constrains('effective_date', 'end_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_reclassify | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:219 | Không | - | - | - | - | - | %s "Expired date" must be greater than "Effective date". | - |

### `_compute_adjustment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_reclassify | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:250 | Không | - | adjustment | - | - | - | - | - |

### `_compute_label`
Decorator: `api.depends('is_concurrent', 'new_job_id', 'effective_date', 'reclassify_type_id', 'end_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_reclassify | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:120 | Không | - | label_widget | - | - | - | - | - |

### `_compute_name`
Decorator: `api.depends('reclassify_type_id', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:25 | Không | - | name | - | - | - | - | - |

### `_create_task`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_task_template | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:36 | Không | - | - | tạo project.task | - | 1 | - | gọi _get_task_default_values |

### `_get_mail_thread_data_attachments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_reclassify | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:14 | Có | 0/1 | - | - | - | - | - | - |

### `_get_task_default_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_project_task_template | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:9 | Không | - | - | - | - | - | - | - |

### `_onchange_current_employee_id`
Decorator: `api.onchange('employee_id')`, `api.depends_context('default_employee_id', 'reclassify_default_new_datas')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_reclassify | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:81 | Không | - | address_id, annual_leave_days, current_address_id, current_annual_leave_days, current_department_id, current_grade_id, current_headcount_id, current_job_id, current_resource_calendar_id, new_departmen | - | - | - | - | gọi _update_new_info_with_default_data |

### `_onchange_current_employee_set_option`
Decorator: `api.onchange('employee_id', 'end_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:19 | Không | - | current_employee_option, employee_option | - | - | - | - | - |

### `_onchange_reclassify_type`
Decorator: `api.onchange('reclassify_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_reclassify | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:112 | Không | - | mode | - | - | - | - | - |

### `_track_change`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_reclassify | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:225 | Không | - | - | - | - | - | - | - |

### `_update_new_info_with_default_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_reclassify | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:108 | Không | - | - | - | - | - | - | - |

### `action_print_mail_merge_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_reclassify_report | Tùy chỉnh Xboss | models/reclassify.py:8 | Không | - | - | - | - | 1 | f'Template is belong to other company: {report_template_id.company_id.name}'; f'Missing template on reclassify type' | mở ir.actions.act_url |

### `apply_to_expired`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_reclassify | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:186 | Không | - | is_expired, state | - | - | - | - | - |

### `get_data_export`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_reclassify_report | Tùy chỉnh Xboss | models/reclassify.py:24 | Có | 0/2 | __date_now | - | - | - | - | - |

### `set_to_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_reclassify | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:193 | Không | - | end_date, is_expired, resource_calendar_id, state | - | - | - | Expired date is set. Unable to set as cancel. | - |

### `set_to_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_reclassify | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:136 | Không | - | state | - | - | - | Can't set the effective reclassification to draft | - |

### `set_to_expired`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_reclassify | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:171 | Không | - | - | - | - | - | State must be confirmed. Unable to set as expired. | ref xb_hr_reclassify.hr_reclassify_employee_update_end_date; mở hr.reclassify.employee |

### `set_to_submit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_reclassify | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:280 | Không | - | state | - | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_reclassify | Tùy chỉnh Xboss | models/hr_reclassify_employee.py:274 | Có | 1/0 | - | - | - | - | You cannot delete decision which is not draft ! | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_reclassify_onboard_action | Employee Onboard | tree,form | [('reclassify_type_id.option','=','onboard')] | - | xb_hr_reclassify |
| hr_reclassify_employee_action | Employee Reclassification | tree,form | [('reclassify_type_id.option','=','reclassify')] | - | xb_hr_reclassify |
| hr_reclassify_offboard_action | Employee Offboard | tree,form | [('reclassify_type_id.option','=','offboard')] | - | xb_hr_reclassify |
| hr_reclassify_reward_pa_action | PA Reward | tree,form | [('reclassify_type_id', '=', ref('cc1_hr_reclassify.hr_reclassify_type_reward_pa'))] | {'default_reclassify_type_id': ref('cc1_hr_reclassify.hr_reclassify_type_reward_pa')} | cc1_hr_reclassify |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| hr_reclassify_onboard_menu | Onboard | hr_reclassify_employee_management_menu | - | xb_hr_reclassify |
| hr_reclassify_employee_menu | Reclassify | hr_reclassify_employee_management_menu | - | xb_hr_reclassify |
| hr_reclassify_offboard_menu | Offboard | hr_reclassify_employee_management_menu | - | xb_hr_reclassify |
| hr_reclassify_reward_menu | Reward | xb_hr_reclassify.hr_reclassify_employee_management_menu | - | cc1_hr_reclassify |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_print_14_form_qdtv_theo_don_nghi_viec_template | 14. FORM_QĐTV_THEO ĐƠN NGHỈ VIỆC | controller | 14_form_qdtv_theo_don_nghi_viec | - | cc1_hr_reclassify |

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| hr_reclassify_update_expired_action_server | Reclassify Update Expire | 1 days | - | reclass_expired = env['hr.reclassify.employee'].search([     ('mode', '=', 'concurrent'),     ('state', '=', 'confirm'),     ('end_date', '!=', False),     ('end_date', '<=', datetime.date.today()) ]) | xb_hr_reclassify |
| hr_reclassify_run_confirm_action_server | Reclassify: Run Confirm | 1 days | - | to_confirms = model.search([('state', '=', 'submit'), ('effective_date', '<=', datetime.date.today())]) if to_confirms:     to_confirms.set_to_confirm() | xb_hr_reclassify |

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_server_print_contract_docx | Report(DOCX) | code | xb_hr_reclassify.model_hr_reclassify_employee | xb_hr_reclassify_report |

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| hr_reclassify_employee_company_rule | Reclassify Employee Multi Company Rule | ['\|', ('company_id', '=', False), ('company_id', 'in', company_ids)] | - | - | xb_hr_reclassify |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `group_reclassify_manager` | RWCD | xb_hr_reclassify |
| `group_reclassify_user` | RWCD | xb_hr_reclassify |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_hr_reclassify.group_reclassify_user` | User | hr.group_hr_user |
| `xb_hr_reclassify.group_reclassify_manager` | Manager | group_reclassify_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| env_ref | Trung bình | xb_hr_reclassify/models/hr_reclassify_employee.py:171 set_to_expired | Tham chiếu cứng: xb_hr_reclassify.hr_reclassify_employee_update_end_date |
| sudo | Trung bình | xb_hr_reclassify_report/models/reclassify.py:8 action_print_mail_merge_report | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_reclassify_contract_appendix/models/hr_reclassify_employee.py:18 create_appendix | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_project_task_template/models/hr_reclassify_employee.py:36 _create_task | Chạy quyền hệ thống (1 chỗ) |
| sensitive_button_no_group | Trung bình | xb_hr_reclassify/views/hr_reclassify_employee_view.xml hr_reclassify_employee_form_basic | Nút Confirmed (set_to_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_hr_reclassify/views/hr_reclassify_employee_view.xml hr_reclassify_employee_form_basic | Nút Set to Draft (set_to_draft) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_hr_reclassify/views/hr_reclassify_employee_view.xml hr_reclassify_employee_form_basic | Nút Cancel (set_to_cancel) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | xb_hr_reclassify/models/hr_reclassify_employee.py:27 | Trường adjustment không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/hr_reclassify_employee.py:7 | Trường applicant_id không có trên view nào đã quét |
| cron | Thông tin | xb_hr_reclassify/data/cron_task.xml | Cron Reclassify Update Expire (1 days) |
| cron | Thông tin | xb_hr_reclassify/data/cron_task.xml | Cron Reclassify: Run Confirm (1 days) |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: xb_web_list_rowspan
