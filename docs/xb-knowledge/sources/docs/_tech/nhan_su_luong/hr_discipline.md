# Hồ sơ kỹ thuật: `hr.discipline`

Mô tả: Disciplines  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Disciplines, _check_company_auto=True

## Số liệu

- Trường: 29 (Xboss 29, chuẩn bị sửa 0)
- Hàm: 17 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 5 (Xboss 5); báo cáo 0; cron 0; record rule 5
- Phát hiện: {'Cao': 0, 'Trung bình': 5, 'Thấp': 3, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_discipline | Tùy chỉnh Xboss | define | models/hr_discipline.py:27 |
| xb_hr_decision | Tùy chỉnh Xboss | extend | models/hr_discipline.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| States | `state` | Selection | Tùy chỉnh Xboss | - | True | draft | - | `DISCIPLINE_STATES` | xb_hr_discipline:40 | - |
| Description | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_discipline:42 | - |
| Color Index | `color` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_discipline:43 | - |
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.employee | xb_hr_discipline:47 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.user.company_id | - | res.company | xb_hr_discipline:50 | - |
| Department | `department_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.department | xb_hr_discipline:52 | - |
| Job | `job_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.job | xb_hr_discipline:54 | - |
| Manager | `manager_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.employee | xb_hr_discipline:55 | - |
| Decision No | `decision_no` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_discipline:58 | - |
| Violation Date | `date_request` | Datetime | Tùy chỉnh Xboss | True | - | lambda *a: fields.Datetime.now() | - | - | xb_hr_discipline:59 | - |
| Effective Date | `effective_date` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_discipline:61 | - |
| Expired Date | `expired_date` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_discipline:62 | - |
| Violation Type | `violation_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.violation.type | xb_hr_discipline:63 | - |
| Corrective Action | `corrective_action_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.corrective.action | xb_hr_discipline:65 | - |
| Verdict | `verdict` | Selection | Tùy chỉnh Xboss | - | - | guilty | - | `[('guilty', _('Guilty')), ('not_guilty', _('Not Guilty'))]` | xb_hr_discipline:68 | - |
| Manager Comments | `note` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_discipline:72 | - |
| Employee Statement | `employee_statement` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_discipline:73 | - |
| Employee Appeal | `employee_appeal` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_discipline:74 | - |
| Attachments | `attachment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | ir.attachment | xb_hr_discipline:75 | - |
| - | `salary_adjustment` | Selection | Tùy chỉnh Xboss | - | - | - | related `corrective_action_id.salary_adjustment` | - | xb_hr_discipline:78 | - |
| Salary Deduction | `salary_adjustment_option` | Selection | Tùy chỉnh Xboss | True | - | fix_amount | - | `DEDUCTION_OPTION` | xb_hr_discipline:79 | - |
| Days | `salary_adjustment_days` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_discipline:80 | - |
| Amount | `salary_adjustment_amount` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_discipline:81 | - |
| Based On | `salary_adjustment_based_on` | Selection | Tùy chỉnh Xboss | - | - | - | - | `basic` = Basic ; `gross` = Gross  | xb_hr_discipline:82 | - |
| Action | `server_action_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `corrective_action_id.server_action_id` | ir.actions.server | xb_hr_discipline:83 | - |
| Reported in last payslips | `payslip_status` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_discipline:85 | - |
| Decision | `decision_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.decision | xb_hr_decision:7 | - |
| Code | `code` | Char | Tùy chỉnh Xboss | - | - | - | related `employee_id.code` | - | xb_hr_decision:9 | - |
| Approver | `approver_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_hr_decision:10 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `code` | related | employee_id.code | - |
| `company_id` | field_default | lambda self: self.env.user.company_id | xb_hr_discipline |
| `date_request` | field_default | lambda *a: fields.Datetime.now() | xb_hr_discipline |
| `department_id` | onchange | ['company_id'] | xb_hr_discipline change_company |
| `department_id` | onchange | ['employee_id'] | xb_hr_discipline onchange_employee_id |
| `employee_id` | onchange | ['company_id'] | xb_hr_discipline change_company |
| `job_id` | onchange | ['company_id'] | xb_hr_discipline change_company |
| `job_id` | onchange | ['employee_id'] | xb_hr_discipline onchange_employee_id |
| `manager_id` | onchange | ['employee_id'] | xb_hr_discipline onchange_employee_id |
| `salary_adjustment` | related | corrective_action_id.salary_adjustment | - |
| `salary_adjustment` | onchange | ['corrective_action_id'] | xb_hr_discipline onchange_corrective_action |
| `salary_adjustment_amount` | onchange | ['corrective_action_id'] | xb_hr_discipline onchange_corrective_action |
| `salary_adjustment_based_on` | onchange | ['corrective_action_id'] | xb_hr_discipline onchange_corrective_action |
| `salary_adjustment_days` | onchange | ['corrective_action_id'] | xb_hr_discipline onchange_corrective_action |
| `salary_adjustment_option` | field_default | fix_amount | xb_hr_discipline |
| `salary_adjustment_option` | onchange | ['corrective_action_id'] | xb_hr_discipline onchange_corrective_action |
| `server_action_id` | related | corrective_action_id.server_action_id | - |
| `state` | field_default | draft | xb_hr_discipline |
| `verdict` | field_default | guilty | xb_hr_discipline |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `onchange_corrective_action` | corrective_action_id | salary_adjustment, salary_adjustment_amount, salary_adjustment_based_on, salary_adjustment_days, salary_adjustment_option | xb_hr_discipline/models/hr_discipline.py:89 |
| `change_company` | company_id | department_id, employee_id, job_id | xb_hr_discipline/models/hr_discipline.py:291 |
| `onchange_employee_id` | employee_id | department_id, job_id, manager_id | xb_hr_discipline/models/hr_discipline.py:297 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Submit | `action_submit` | object | state not in ['draft'] | - | - | xb_hr_discipline |
| Confirm | `action_confirm` | object | state not in ['to_confirm'] | - | - | xb_hr_discipline |
| Approve | `action_approve` | object | state not in ['to_approve'] | - | - | xb_hr_discipline |
| Cancel | `action_cancel` | object | state not in ['to_confirm','to_approve','validate'] | - | - | xb_hr_discipline |
| Set to Draft | `action_draft` | object | state not in ['to_confirm','cancel'] | - | - | xb_hr_discipline |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_approver`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_discipline | Tùy chỉnh Xboss | models/hr_discipline.py:101 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_decision | Tùy chỉnh Xboss | models/hr_discipline.py:12 | Có | 1/0 | - | - | - | - | - | - |

### `action_change_state`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_discipline | Tùy chỉnh Xboss | models/hr_discipline.py:132 | Không | - | - | - | - | - | - | gọi _state_changeable,activity_update,move_to_state |
| 2 | xb_hr_decision | Tùy chỉnh Xboss | models/hr_discipline.py:22 | Có | 1/0 | - | - | - | - | - | gọi _state_changeable,move_to_state |

### `activity_update`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_discipline | Tùy chỉnh Xboss | models/hr_discipline.py:104 | Không | - | - | - | - | 5 | - | activity_feedback,activity_schedule,activity_unlink |
| 2 | xb_hr_decision | Tùy chỉnh Xboss | models/hr_discipline.py:17 | Có | 0/0 | - | - | - | - | - | - |

### `_get_reviewer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_discipline | Tùy chỉnh Xboss | models/hr_discipline.py:96 | Không | - | - | - | - | - | - | - |

### `_state_changeable`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_discipline | Tùy chỉnh Xboss | models/hr_discipline.py:186 | Không | - | - | - | - | - | - | - |

### `action_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_discipline | Tùy chỉnh Xboss | models/hr_discipline.py:156 | Không | - | - | - | - | - | - | gọi action_change_state |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_discipline | Tùy chỉnh Xboss | models/hr_discipline.py:170 | Không | - | - | - | - | - | - | gọi action_change_state |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_discipline | Tùy chỉnh Xboss | models/hr_discipline.py:148 | Không | - | - | - | - | - | - | gọi action_change_state |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_discipline | Tùy chỉnh Xboss | models/hr_discipline.py:178 | Không | - | - | - | - | - | - | gọi action_change_state |

### `action_submit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_discipline | Tùy chỉnh Xboss | models/hr_discipline.py:140 | Không | - | - | - | - | - | - | gọi action_change_state |

### `change_company`
Decorator: `api.onchange('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_discipline | Tùy chỉnh Xboss | models/hr_discipline.py:291 | Không | - | department_id, employee_id, job_id | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_discipline | Tùy chỉnh Xboss | models/hr_discipline.py:272 | Có | 2/0 | - | tạo ? | - | - | - | - |

### `move_to_state`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_discipline | Tùy chỉnh Xboss | models/hr_discipline.py:287 | Không | - | state | - | - | - | - | - |

### `onchange_corrective_action`
Decorator: `api.onchange('corrective_action_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_discipline | Tùy chỉnh Xboss | models/hr_discipline.py:89 | Không | - | salary_adjustment, salary_adjustment_amount, salary_adjustment_based_on, salary_adjustment_days, salary_adjustment_option | - | - | - | - | - |

### `onchange_employee_id`
Decorator: `api.onchange('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_discipline | Tùy chỉnh Xboss | models/hr_discipline.py:297 | Không | - | department_id, job_id, manager_id | - | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_discipline | Tùy chỉnh Xboss | models/hr_discipline.py:255 | Có | 1/0 | - | - | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_discipline | Tùy chỉnh Xboss | models/hr_discipline.py:263 | Có | 1/0 | - | - | - | - | - | gọi _state_changeable |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_discipline_action_open_view | Disciplines | kanban,tree,pivot,graph,form | [('employee_id', '!=', False)] | - | xb_hr_discipline |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| hr_discipline_menu_view | Disciplines | hr.menu_hr_root | xb_hr_discipline.group_hr_discipline_user | xb_hr_discipline |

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
| hr_discipline_rule_group_user_read_write | Base User | [           '\|',           '&',             ('employee_id.user_id', '=', user.id),             ('employee_id.parent_id', '=', False),           ('employee_id.parent_id.user_id', '=', user.id)         | ['base.group_user'] | {'create': 'False', 'unlink': 'False'} | xb_hr_discipline |
| hr_discipline_rule_group_hr_discipline_user_read_create | Hr Discipline User Read/Create | [(1,'=',1)] | ['xb_hr_discipline.group_hr_discipline_user'] | {'write': 'False', 'unlink': 'False'} | xb_hr_discipline |
| hr_discipline_rule_group_hr_discipline_user_write_delete | Hr Discipline User Write/Unlink | [         '\|',         '\|',         ('employee_id.user_id', '=', user.id),         ('employee_id.parent_id.user_id', '=', user.id),         ('create_uid', '=', user.id)       ] | ['xb_hr_discipline.group_hr_discipline_user'] | {'read': 'False', 'create': 'False'} | xb_hr_discipline |
| hr_discipline_rule_group_hr_discipline_manager | Hr Discipline Manager | [(1,'=',1)] | ['xb_hr_discipline.group_hr_discipline_manager'] | - | xb_hr_discipline |
| hr_discipline_rule_multi_company | Discipline Multi Company | ['\|',('company_id','=',False),('company_id','in', company_ids)] | - | - | xb_hr_discipline |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | RW-- | xb_hr_discipline |
| `xb_hr_discipline.group_hr_discipline_user` | RWCD | xb_hr_discipline |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `xb_hr_discipline.group_hr_discipline_user` | Hr Discipline User | base.group_user |
| `xb_hr_discipline.group_hr_discipline_manager` | Hr Discipline Manager | xb_hr_discipline.group_hr_discipline_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | xb_hr_discipline/models/hr_discipline.py:104 activity_update | Chạy quyền hệ thống (5 chỗ) |
| sensitive_button_no_group | Trung bình | xb_hr_discipline/views/hr_discipline_views.xml hr_discipline_view_form | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_hr_discipline/views/hr_discipline_views.xml hr_discipline_view_form | Nút Approve (action_approve) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_hr_discipline/views/hr_discipline_views.xml hr_discipline_view_form | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_hr_discipline/views/hr_discipline_views.xml hr_discipline_view_form | Nút Set to Draft (action_draft) không giới hạn nhóm trên view |
| todo_debug | Thấp | xb_hr_discipline/models/hr_discipline.py:263 write | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | xb_hr_discipline/models/hr_discipline.py:85 | Trường payslip_status không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_decision/models/hr_discipline.py:9 | Trường code không có trên view nào đã quét |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Submit

- Điểm vào: Submit (hàm action_submit)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_discipline (models/hr_discipline.py:140), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: action_change_state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Set to Draft

- Điểm vào: Set to Draft (hàm action_draft)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_discipline (models/hr_discipline.py:178), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: action_change_state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Confirm

- Điểm vào: Confirm (hàm action_confirm)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_discipline (models/hr_discipline.py:148), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: action_change_state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Cancel

- Điểm vào: Cancel (hàm action_cancel)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_discipline (models/hr_discipline.py:170), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: action_change_state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Approve

- Điểm vào: Approve (hàm action_approve)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_discipline (models/hr_discipline.py:156), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: action_change_state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Lưu thay đổi

- Điểm vào: Lưu thay đổi (hàm write)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_discipline (models/hr_discipline.py:263), Tùy chỉnh Xboss, gọi super
- Hàm phụ được gọi: _state_changeable
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Xóa

- Điểm vào: Xóa (hàm unlink)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_discipline (models/hr_discipline.py:255), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_discipline (models/hr_discipline.py:272), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
