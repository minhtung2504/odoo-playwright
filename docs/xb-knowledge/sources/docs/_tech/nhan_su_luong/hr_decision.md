# Hồ sơ kỹ thuật: `hr.decision`

Mô tả: Decision  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Decision, _check_company_auto=True

## Số liệu

- Trường: 26 (Xboss 26, chuẩn bị sửa 0)
- Hàm: 15 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 7 (Xboss 7); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 6, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_decision | Tùy chỉnh Xboss | define | models/hr_decision.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Description | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_decision:10 | - |
| Type | `type` | Selection | Tùy chỉnh Xboss | - | - | award | - | `award` = Award; `discipline` = Discipline | xb_hr_decision:11 | - |
| Decision No | `decision_no` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_decision:12 | - |
| Award Date | `date_request` | Datetime | Tùy chỉnh Xboss | True | - | lambda *a: fields.Datetime.now() | - | - | xb_hr_decision:13 | - |
| Manager Comments | `note` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_decision:14 | - |
| Award Type | `award_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.award.type | xb_hr_decision:16 | - |
| Honour Action | `honour_action_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.honour.action | xb_hr_decision:17 | - |
| Awards | `award_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.award | xb_hr_decision:18 | - |
| Violation Type | `violation_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.violation.type | xb_hr_decision:21 | - |
| Corrective Action | `corrective_action_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.corrective.action | xb_hr_decision:22 | - |
| Disciplines | `discipline_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.discipline | xb_hr_decision:23 | - |
| Effective Date | `effective_date` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_decision:24 | - |
| Expired Date | `expired_date` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_decision:25 | - |
| Apply For | `apply_for` | Selection | Tùy chỉnh Xboss | - | - | company | - | `company` = Company; `department` = Department; `employee` = Employee | xb_hr_decision:27 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.user.company_id | - | res.company | xb_hr_decision:28 | - |
| Department | `department_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.department | xb_hr_decision:29 | - |
| Employees | `employee_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.employee | xb_hr_decision:30 | - |
| Approver | `approver_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_hr_decision:31 | - |
| Reviewer | `reviewer_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_hr_decision:32 | - |
| - | `salary_adjustment` | Selection | Tùy chỉnh Xboss | - | - | none | - | `[('none', _('None')), ('deduction', _('Deduction')), ('add_salary', _('Add Salary'))]` | xb_hr_decision:34 | - |
| Salary Deduction | `salary_adjustment_option` | Selection | Tùy chỉnh Xboss | True | - | fix_amount | - | `[('fix_amount', _('With Amount')), ('salary_day', _('With Salary Days'))]` | xb_hr_decision:39 | - |
| Days | `salary_adjustment_days` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_decision:43 | - |
| Amount | `salary_adjustment_amount` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_decision:44 | - |
| Based On | `salary_adjustment_based_on` | Selection | Tùy chỉnh Xboss | - | - | - | - | `basic` = Basic ; `gross` = Gross  | xb_hr_decision:45 | - |
| Action | `server_action_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | ir.actions.server | xb_hr_decision:46 | - |
| States | `state` | Selection | Tùy chỉnh Xboss | - | True | draft | - | `[('draft', _('Draft')), ('to_confirm', _('Submited')), ('to_approve', _('Confirmed')), ('validate', _('Approved')), ('cancel', _('Cancelled'))]` | xb_hr_decision:48 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `apply_for` | field_default | company | xb_hr_decision |
| `award_ids` | onchange | ['type', 'apply_for'] | xb_hr_decision onchange_type |
| `award_type_id` | onchange | ['type', 'apply_for'] | xb_hr_decision onchange_type |
| `company_id` | field_default | lambda self: self.env.user.company_id | xb_hr_decision |
| `corrective_action_id` | onchange | ['type', 'apply_for'] | xb_hr_decision onchange_type |
| `date_request` | field_default | lambda *a: fields.Datetime.now() | xb_hr_decision |
| `discipline_ids` | onchange | ['type', 'apply_for'] | xb_hr_decision onchange_type |
| `employee_ids` | onchange | ['type', 'apply_for'] | xb_hr_decision onchange_type |
| `honour_action_id` | onchange | ['type', 'apply_for'] | xb_hr_decision onchange_type |
| `salary_adjustment` | field_default | none | xb_hr_decision |
| `salary_adjustment` | onchange | ['corrective_action_id'] | xb_hr_decision onchange_corrective_action |
| `salary_adjustment` | onchange | ['honour_action_id'] | xb_hr_decision onchange_honour_action |
| `salary_adjustment_amount` | onchange | ['corrective_action_id'] | xb_hr_decision onchange_corrective_action |
| `salary_adjustment_amount` | onchange | ['honour_action_id'] | xb_hr_decision onchange_honour_action |
| `salary_adjustment_based_on` | onchange | ['corrective_action_id'] | xb_hr_decision onchange_corrective_action |
| `salary_adjustment_based_on` | onchange | ['honour_action_id'] | xb_hr_decision onchange_honour_action |
| `salary_adjustment_days` | onchange | ['corrective_action_id'] | xb_hr_decision onchange_corrective_action |
| `salary_adjustment_days` | onchange | ['honour_action_id'] | xb_hr_decision onchange_honour_action |
| `salary_adjustment_option` | field_default | fix_amount | xb_hr_decision |
| `salary_adjustment_option` | onchange | ['corrective_action_id'] | xb_hr_decision onchange_corrective_action |
| `salary_adjustment_option` | onchange | ['honour_action_id'] | xb_hr_decision onchange_honour_action |
| `server_action_id` | onchange | ['corrective_action_id'] | xb_hr_decision onchange_corrective_action |
| `server_action_id` | onchange | ['honour_action_id'] | xb_hr_decision onchange_honour_action |
| `state` | field_default | draft | xb_hr_decision |
| `type` | field_default | award | xb_hr_decision |
| `type` | action_context | 'award' | xb_hr_decision hr_award_decision_action |
| `type` | action_context | 'discipline' | xb_hr_decision hr_discipline_decision_action |
| `violation_type_id` | onchange | ['type', 'apply_for'] | xb_hr_decision onchange_type |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `onchange_corrective_action` | corrective_action_id | salary_adjustment, salary_adjustment_amount, salary_adjustment_based_on, salary_adjustment_days, salary_adjustment_option, server_action_id | xb_hr_decision/models/hr_decision.py:57 |
| `onchange_honour_action` | honour_action_id | salary_adjustment, salary_adjustment_amount, salary_adjustment_based_on, salary_adjustment_days, salary_adjustment_option, server_action_id | xb_hr_decision/models/hr_decision.py:66 |
| `onchange_type` | type, apply_for | award_ids, award_type_id, corrective_action_id, discipline_ids, employee_ids, honour_action_id, violation_type_id | xb_hr_decision/models/hr_decision.py:75 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Apply | `apply_employees` | object | - | - | - | xb_hr_decision |
| Generate Lines | `generate_lines` | object | state not in ['draft'] | - | - | xb_hr_decision |
| Submit | `action_submit` | object | state not in ['draft'] | - | - | xb_hr_decision |
| Confirm | `action_confirm` | object | state not in ['to_confirm'] | - | - | xb_hr_decision |
| Approve | `action_approve` | object | state not in ['to_approve'] | - | - | xb_hr_decision |
| Cancel | `action_cancel` | object | state not in ['to_confirm','to_approve','validate'] | - | - | xb_hr_decision |
| Set to Draft | `action_draft` | object | state not in ['to_confirm','cancel'] | - | - | xb_hr_decision |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_approver`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_decision | Tùy chỉnh Xboss | models/hr_decision.py:92 | Không | - | - | - | - | - | - | - |

### `_get_reviewer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_decision | Tùy chỉnh Xboss | models/hr_decision.py:89 | Không | - | - | - | - | - | - | - |

### `action_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_decision | Tùy chỉnh Xboss | models/hr_decision.py:247 | Không | - | state | - | - | - | Department in lines must be the same with department in the decision ! | gọi activity_update |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_decision | Tùy chỉnh Xboss | models/hr_decision.py:263 | Không | - | state | - | - | - | - | gọi activity_update |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_decision | Tùy chỉnh Xboss | models/hr_decision.py:235 | Không | - | state | - | - | - | - | gọi activity_update |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_decision | Tùy chỉnh Xboss | models/hr_decision.py:275 | Không | - | state | - | - | - | - | gọi activity_update |

### `action_submit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_decision | Tùy chỉnh Xboss | models/hr_decision.py:198 | Không | - | state | - | - | - | Data line not found; Data out of sync! Please re-generate lines; Data out of sync! Please re-generate lines | gọi activity_update |

### `activity_update`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_decision | Tùy chỉnh Xboss | models/hr_decision.py:95 | Không | - | - | - | - | 7 | - | activity_feedback,activity_schedule,activity_unlink |

### `apply_employees`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_decision | Tùy chỉnh Xboss | models/hr_decision.py:155 | Không | - | - | - | - | - | - | gọi get_line_datas |

### `generate_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_decision | Tùy chỉnh Xboss | models/hr_decision.py:124 | Không | - | - | - | - | - | You cannot generate lines which is not draft !; Please switch to %s company! | ref xb_hr_decision.view_hr_decision_employees; mở hr.decision; gọi get_line_datas |

### `get_line_datas`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_decision | Tùy chỉnh Xboss | models/hr_decision.py:160 | Không | - | award_ids, discipline_ids, award_type_id, corrective_action_id, effective_date, expired_date, honour_action_id, violation_type_id | - | - | - | - | - |

### `onchange_corrective_action`
Decorator: `api.onchange('corrective_action_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_decision | Tùy chỉnh Xboss | models/hr_decision.py:57 | Không | - | salary_adjustment, salary_adjustment_amount, salary_adjustment_based_on, salary_adjustment_days, salary_adjustment_option, server_action_id | - | - | - | - | - |

### `onchange_honour_action`
Decorator: `api.onchange('honour_action_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_decision | Tùy chỉnh Xboss | models/hr_decision.py:66 | Không | - | salary_adjustment, salary_adjustment_amount, salary_adjustment_based_on, salary_adjustment_days, salary_adjustment_option, server_action_id | - | - | - | - | - |

### `onchange_type`
Decorator: `api.onchange('type', 'apply_for')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_decision | Tùy chỉnh Xboss | models/hr_decision.py:75 | Không | - | award_ids, award_type_id, corrective_action_id, discipline_ids, employee_ids, honour_action_id, violation_type_id | - | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_decision | Tùy chỉnh Xboss | models/hr_decision.py:287 | Có | 1/0 | - | - | - | - | You cannot delete decisions which not in draft ! | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_award_decision_action | Award Decision | tree,form | [('type', '=', 'award')] | {'default_type': 'award'} | xb_hr_decision |
| hr_discipline_decision_action | Discipline Decision | tree,form | [('type', '=', 'discipline')] | {'default_type': 'discipline'} | xb_hr_decision |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| hr_award_decision_menu_view | Award Decision | hr_decision_menu_employee_view_root | xb_hr_discipline.group_hr_discipline_user,xb_hr_award.group_hr_award_user | xb_hr_decision |
| hr_discipline_menu_view | Disciplinesss Decision | hr_decision_menu_employee_view_root | xb_hr_discipline.group_hr_discipline_user,xb_hr_award.group_hr_award_user | xb_hr_decision |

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
| hr_decision_company_rule | Decision Multi Company Rule | ['\|', ('company_id', '=', False), ('company_id', 'in', company_ids)] | - | - | xb_hr_decision |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | RWCD | xb_hr_decision |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | xb_hr_decision/models/hr_decision.py:95 activity_update | Chạy quyền hệ thống (7 chỗ) |
| env_ref | Trung bình | xb_hr_decision/models/hr_decision.py:124 generate_lines | Tham chiếu cứng: xb_hr_decision.view_hr_decision_employees |
| sensitive_button_no_group | Trung bình | xb_hr_decision/views/hr_decision_views.xml hr_decision_view_form | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_hr_decision/views/hr_decision_views.xml hr_decision_view_form | Nút Approve (action_approve) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_hr_decision/views/hr_decision_views.xml hr_decision_view_form | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_hr_decision/views/hr_decision_views.xml hr_decision_view_form | Nút Set to Draft (action_draft) không giới hạn nhóm trên view |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Generate Lines

- Điểm vào: Generate Lines (hàm generate_lines)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_decision (models/hr_decision.py:124), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: You cannot generate lines which is not draft !; Please switch to %s company!
- Hàm phụ được gọi: get_line_datas
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Submit

- Điểm vào: Submit (hàm action_submit)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_decision (models/hr_decision.py:198), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: Data line not found; Data out of sync! Please re-generate lines
- Hàm phụ được gọi: activity_update
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Approve

- Điểm vào: Approve (hàm action_approve)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_decision (models/hr_decision.py:247), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: Department in lines must be the same with department in the decision !
- Hàm phụ được gọi: activity_update
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Apply

- Điểm vào: Apply (hàm apply_employees)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_decision (models/hr_decision.py:155), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: get_line_datas
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Set to Draft

- Điểm vào: Set to Draft (hàm action_draft)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_decision (models/hr_decision.py:275), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: activity_update
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Confirm

- Điểm vào: Confirm (hàm action_confirm)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_decision (models/hr_decision.py:235), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: activity_update
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Cancel

- Điểm vào: Cancel (hàm action_cancel)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_decision (models/hr_decision.py:263), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: activity_update
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Xóa

- Điểm vào: Xóa (hàm unlink)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_decision (models/hr_decision.py:287), Tùy chỉnh Xboss, gọi super
- Báo lỗi: You cannot delete decisions which not in draft !
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
