# Hồ sơ kỹ thuật: `staffing.plan.custom`

Mô tả: Staffing Plan Custom  
Loại: model  
Kế thừa: `portal.mixin`, `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _rec_name=name_custom, _description=Staffing Plan Custom, _order=create_date desc, id desc

## Số liệu

- Trường: 25 (Xboss 25, chuẩn bị sửa 0)
- Hàm: 15 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 6 (Xboss 6); báo cáo 1; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 6, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| job_staffing_plan_manpower | Tùy chỉnh Xboss | define | models/staffing_plan.py:13 |
| cc1_hcm_recruitment_staffing_plan | Tùy chỉnh Xboss | extend | models/staffing_plan_custom.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Number | `name_custom` | Char | Tùy chỉnh Xboss | - | True | lambda self: _('New') | - | - | job_staffing_plan_manpower:21 | - |
| Job Plan | `plan_name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | job_staffing_plan_manpower:27 | - |
| Year | `year` | Integer | Tùy chỉnh Xboss | True | - | - | - | - | job_staffing_plan_manpower:32 | - |
| Jobs | `job_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_job_ids` | hr.job | job_staffing_plan_manpower:37 | - |
| Period Type | `period_type` | Selection | Tùy chỉnh Xboss | - | - | month | - | `quarter` = Quarter; `month` = Month | job_staffing_plan_manpower:42 | - |
| From Date | `from_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | job_staffing_plan_manpower:50 | - |
| To Date | `to_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | job_staffing_plan_manpower:54 | - |
| Department | `department_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.department | job_staffing_plan_manpower:58 | - |
| Assigned To | `assign_user_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | job_staffing_plan_manpower:63 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | - | - | draft | - | `draft` = Draft; `confirmed` = Confirmed; `approved` = Approved; `done` = Done; `cancel` = Cancelled; `reject` = Rejected | job_staffing_plan_manpower:68 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | True | lambda self: self.env.company | - | res.company | job_staffing_plan_manpower:80 | - |
| Create Date | `date_created` | Date | Tùy chỉnh Xboss | - | - | fields.date.today() | - | - | job_staffing_plan_manpower:86 | - |
| Comment | `comment` | Text | Tùy chỉnh Xboss | - | - | - | - | - | job_staffing_plan_manpower:91 | - |
| Staffing Plan Details | `staffing_planline_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | staffing.plan.line.custom | job_staffing_plan_manpower:95 | - |
| Confirmed By | `confirm_user_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.users | job_staffing_plan_manpower:101 | - |
| Confirmed Date | `confirm_date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | job_staffing_plan_manpower:107 | - |
| Approved By | `approve_user_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.users | job_staffing_plan_manpower:112 | - |
| Approved Date | `approve_date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | job_staffing_plan_manpower:118 | - |
| Rejected By | `reject_user_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.users | job_staffing_plan_manpower:123 | - |
| Rejected Date | `reject_date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | job_staffing_plan_manpower:129 | - |
| Done By | `done_user_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.users | job_staffing_plan_manpower:134 | - |
| Done Date | `done_date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | job_staffing_plan_manpower:140 | - |
| Cancelled By | `cancel_user_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.users | job_staffing_plan_manpower:145 | - |
| Cancelled Date | `cancel_date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | job_staffing_plan_manpower:151 | - |
| - | `department_type` | Selection | Tùy chỉnh Xboss | - | - | - | related `department_id.type` | - | cc1_hcm_recruitment_staffing_plan:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | field_default | lambda self: self.env.company | job_staffing_plan_manpower |
| `date_created` | field_default | fields.date.today() | job_staffing_plan_manpower |
| `department_type` | related | department_id.type | - |
| `from_date` | onchange | ['year'] | job_staffing_plan_manpower onchange_year |
| `job_ids` | onchange | ['staffing_planline_ids'] | job_staffing_plan_manpower onchange_job_id |
| `job_ids` | compute | ['staffing_planline_ids', 'staffing_planline_ids.job_id'] | job_staffing_plan_manpower |
| `name_custom` | field_default | lambda self: _('New') | job_staffing_plan_manpower |
| `period_type` | field_default | month | job_staffing_plan_manpower |
| `staffing_planline_ids` | onchange | ['department_id'] | job_staffing_plan_manpower onchange_department_id |
| `state` | field_default | draft | job_staffing_plan_manpower |
| `to_date` | onchange | ['year'] | job_staffing_plan_manpower onchange_year |
| `year` | default_get | - | job_staffing_plan_manpower |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `onchange_department_id` | department_id | staffing_planline_ids | job_staffing_plan_manpower/models/staffing_plan.py:165 |
| `onchange_job_id` | staffing_planline_ids | job_ids | job_staffing_plan_manpower/models/staffing_plan.py:179 |
| `onchange_year` | year | from_date, to_date | job_staffing_plan_manpower/models/staffing_plan.py:191 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `job_ids` | `_compute_job_ids` | Không | staffing_planline_ids, staffing_planline_ids.job_id | job_staffing_plan_manpower/models/staffing_plan.py:186 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm | `action_confirm` | object | state not in 'draft' | - | - | job_staffing_plan_manpower |
| Cancel | `action_cancel` | object | state not in 'draft' | - | - | job_staffing_plan_manpower |
| Approve | `action_approve` | object | state not in 'confirmed' | - | - | job_staffing_plan_manpower |
| Reject | `action_reject` | object | state not in 'confirmed' | - | - | job_staffing_plan_manpower |
| Done | `action_done` | object | state not in 'approved' | - | - | job_staffing_plan_manpower |
| Reset to Draft | `action_reset_todraft` | object | state not in 'cancel' | - | - | job_staffing_plan_manpower |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_job_ids`
Decorator: `api.depends('staffing_planline_ids', 'staffing_planline_ids.job_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_staffing_plan_manpower | Tùy chỉnh Xboss | models/staffing_plan.py:186 | Không | - | job_ids | - | - | - | - | - |

### `_generate_staffing_plan_details`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_staffing_plan_manpower | Tùy chỉnh Xboss | models/staffing_plan.py:252 | Không | - | - | - | - | - | - | - |

### `_remove_staffing_plan_details`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_staffing_plan_manpower | Tùy chỉnh Xboss | models/staffing_plan.py:249 | Không | - | - | - | - | 1 | - | - |

### `action_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_staffing_plan_manpower | Tùy chỉnh Xboss | models/staffing_plan.py:225 | Không | - | approve_date, approve_user_id, state | - | - | - | - | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_staffing_plan_manpower | Tùy chỉnh Xboss | models/staffing_plan.py:217 | Không | - | cancel_date, cancel_user_id, state | - | - | - | - | gọi _remove_staffing_plan_details |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_staffing_plan_manpower | Tùy chỉnh Xboss | models/staffing_plan.py:210 | Không | - | confirm_date, confirm_user_id, state | - | - | - | - | - |

### `action_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_staffing_plan_manpower | Tùy chỉnh Xboss | models/staffing_plan.py:240 | Không | - | done_date, done_user_id, state | - | - | - | - | gọi _generate_staffing_plan_details,_remove_staffing_plan_details |

### `action_reject`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_staffing_plan_manpower | Tùy chỉnh Xboss | models/staffing_plan.py:232 | Không | - | reject_date, reject_user_id, state | - | - | - | - | gọi _remove_staffing_plan_details |

### `action_reset_todraft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_staffing_plan_manpower | Tùy chỉnh Xboss | models/staffing_plan.py:256 | Không | - | approve_date, approve_user_id, cancel_date, cancel_user_id, confirm_date, confirm_user_id, done_date, done_user_id, reject_date, reject_user_id, state | - | - | - | - | gọi _remove_staffing_plan_details |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_staffing_plan_manpower | Tùy chỉnh Xboss | models/staffing_plan.py:197 | Có | 0/2 | name_custom | tạo ? | - | - | - | số CT staffing.plan.custom |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_staffing_plan_manpower | Tùy chỉnh Xboss | models/staffing_plan.py:158 | Có | 0/2 | year | - | - | - | - | - |

### `onchange_department_id`
Decorator: `api.onchange('department_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_staffing_plan_manpower | Tùy chỉnh Xboss | models/staffing_plan.py:165 | Không | - | staffing_planline_ids | - | - | - | - | - |

### `onchange_job_id`
Decorator: `api.onchange('staffing_planline_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_staffing_plan_manpower | Tùy chỉnh Xboss | models/staffing_plan.py:179 | Không | - | job_ids | - | - | - | - | - |

### `onchange_year`
Decorator: `api.onchange('year')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_staffing_plan_manpower | Tùy chỉnh Xboss | models/staffing_plan.py:191 | Không | - | from_date, to_date | - | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_staffing_plan_manpower | Tùy chỉnh Xboss | models/staffing_plan.py:204 | Có | 1/0 | - | - | - | - | You can delete only draft entry. | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| staffing_plan_custom_action1 | Staffing Plan | list,form | - | - | job_staffing_plan_manpower |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_staffing_plan_custom | Staffing Plans | menu_recruitment_staffing_plan | - | job_staffing_plan_manpower |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| staffing_plan_report_custom | Staffing Plan | qweb-pdf | job_staffing_plan_manpower.staffing_plan_custom_template | - | job_staffing_plan_manpower |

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
| staffing_plan_custom_comp_rule | Staffing Plan Manpower Custom | ['\|',('company_id','=',False),('company_id', 'in', company_ids)] | - | - | job_staffing_plan_manpower |

## Số chứng từ

| Mã | Tên | Tiền tố | Số chữ số | Theo kỳ | Module |
|---|---|---|---|---|---|
| staffing.plan.custom | Staffing Plan Custom | STAFFING/PLAN/ | 5 | - | job_staffing_plan_manpower |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `hr_recruitment.group_hr_recruitment_user` | RWCD | job_staffing_plan_manpower |
| `xb_hr_recruitment_request.group_user` | R--- | cc1_hcm_recruitment_staffing_plan |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `hr_recruitment.group_hr_recruitment_user` | Officer: Manage all applicants | hr.group_hr_user, group_hr_recruitment_interviewer |
| `hr_recruitment.base.group_user` | - | hr_recruitment.group_applicant_cv_display |
| `xb_hr_recruitment_request.xb_hr_recruitment_request.group_user` | Recruitment Request Users | base.group_user |
| `xb_hr_recruitment_request.hr_recruitment.group_hr_recruitment_user` | - | xb_hr_recruitment_request.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | job_staffing_plan_manpower/models/staffing_plan.py:249 _remove_staffing_plan_details | Chạy quyền hệ thống (1 chỗ) |
| sensitive_button_no_group | Trung bình | job_staffing_plan_manpower/views/staffing_plan_view.xml staffing_plan_custom_form_view | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | job_staffing_plan_manpower/views/staffing_plan_view.xml staffing_plan_custom_form_view | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | job_staffing_plan_manpower/views/staffing_plan_view.xml staffing_plan_custom_form_view | Nút Approve (action_approve) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | job_staffing_plan_manpower/views/staffing_plan_view.xml staffing_plan_custom_form_view | Nút Done (action_done) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | job_staffing_plan_manpower/views/staffing_plan_view.xml staffing_plan_custom_form_view | Nút Reset to Draft (action_reset_todraft) không giới hạn nhóm trên view |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Reset to Draft

- Điểm vào: Reset to Draft (hàm action_reset_todraft)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. job_staffing_plan_manpower (models/staffing_plan.py:256), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _remove_staffing_plan_details
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Reject

- Điểm vào: Reject (hàm action_reject)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. job_staffing_plan_manpower (models/staffing_plan.py:232), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _remove_staffing_plan_details
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Done

- Điểm vào: Done (hàm action_done)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. job_staffing_plan_manpower (models/staffing_plan.py:240), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _generate_staffing_plan_details; _remove_staffing_plan_details
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Confirm

- Điểm vào: Confirm (hàm action_confirm)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. job_staffing_plan_manpower (models/staffing_plan.py:210), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Cancel

- Điểm vào: Cancel (hàm action_cancel)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. job_staffing_plan_manpower (models/staffing_plan.py:217), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _remove_staffing_plan_details
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Approve

- Điểm vào: Approve (hàm action_approve)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. job_staffing_plan_manpower (models/staffing_plan.py:225), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Xóa

- Điểm vào: Xóa (hàm unlink)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. job_staffing_plan_manpower (models/staffing_plan.py:204), Tùy chỉnh Xboss, gọi super
- Báo lỗi: You can delete only draft entry.
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. job_staffing_plan_manpower (models/staffing_plan.py:197), Tùy chỉnh Xboss, gọi super
- Trường được gán: name_custom
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
