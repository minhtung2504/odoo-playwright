# Hồ sơ kỹ thuật: `hr.recruitment.stage`

Mô tả: Recruitment Stages  
Loại: model  
Thuộc tính: _description=Recruitment Stages, _order=sequence

## Số liệu

- Trường: 16 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 3 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr_recruitment | Chuẩn Odoo | define | models/hr_recruitment_stage.py:7 |
| cc1_hcm_recruitment | Tùy chỉnh Xboss | extend | models/hr_recruitment_stage.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Stage Name | `name` | Char | Chuẩn Odoo | True | - | - | - | - | hr_recruitment:12 | - |
| Sequence | `sequence` | Integer | Chuẩn Odoo | - | - | 10 | - | - | hr_recruitment:13 | - |
| Job Specific | `job_ids` | Many2many | Chuẩn Odoo | - | - | - | - | hr.job | hr_recruitment:15 | - |
| Requirements | `requirements` | Text | Chuẩn Odoo | - | - | - | - | - | hr_recruitment:18 | - |
| Email Template | `template_id` | Many2one | Chuẩn Odoo | - | - | - | - | mail.template | hr_recruitment:19 | - |
| Folded in Kanban | `fold` | Boolean | Chuẩn Odoo | - | - | - | - | - | hr_recruitment:22 | - |
| Hired Stage | `hired_stage` | Boolean | Chuẩn Odoo | - | - | - | - | - | hr_recruitment:25 | - |
| Red Kanban Label | `legend_blocked` | Char | Chuẩn Odoo | True | - | lambda self: _('Blocked') | - | - | hr_recruitment:27 | - |
| Green Kanban Label | `legend_done` | Char | Chuẩn Odoo | True | - | lambda self: _('Ready for Next Stage') | - | - | hr_recruitment:29 | - |
| Grey Kanban Label | `legend_normal` | Char | Chuẩn Odoo | True | - | lambda self: _('In Progress') | - | - | hr_recruitment:31 | - |
| - | `is_warning_visible` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_warning_visible` | - | hr_recruitment:33 | - |
| Interview round | `interview_round` | Selection | Tùy chỉnh Xboss | - | - | - | - | `[('interview_1', _('Interview round 1')), ('interview_2', _('Interview round 2')), ('interview_3', _('Interview round 3'))]` | cc1_hcm_recruitment:7 | - |
| Auto send mail | `auto_send_mail` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | cc1_hcm_recruitment:13 | - |
| Report template config | `report_template_config_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | report.template.config | cc1_hcm_recruitment:14 | - |
| Report Dynamic | `report_template_ids` | Many2many | Tùy chỉnh Xboss | - | False | - | related `template_id.report_template_ids` | - | cc1_hcm_recruitment:18 | - |
| Ready to Hire | `is_ready_to_hire` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_is_ready_to_hire` (lưu) | - | cc1_hcm_recruitment:23 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `auto_send_mail` | field_default | True | cc1_hcm_recruitment |
| `is_ready_to_hire` | compute | ['hired_stage'] | cc1_hcm_recruitment |
| `is_warning_visible` | compute | ['hired_stage'] | hr_recruitment |
| `legend_blocked` | field_default | lambda self: _('Blocked') | hr_recruitment |
| `legend_done` | field_default | lambda self: _('Ready for Next Stage') | hr_recruitment |
| `legend_normal` | field_default | lambda self: _('In Progress') | hr_recruitment |
| `report_template_ids` | related | template_id.report_template_ids | - |
| `sequence` | field_default | 10 | hr_recruitment |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `is_warning_visible` | `_compute_is_warning_visible` | Không | hired_stage | hr_recruitment/models/hr_recruitment_stage.py:44 |
| `is_ready_to_hire` | `_compute_is_ready_to_hire` | Có | hired_stage | cc1_hcm_recruitment/models/hr_recruitment_stage.py:30 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_is_ready_to_hire`
Decorator: `api.depends('hired_stage')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_recruitment_stage.py:30 | Không | - | is_ready_to_hire | - | - | - | - | - |

### `_compute_is_warning_visible`
Decorator: `api.depends('hired_stage')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_recruitment_stage.py:44 | Không | - | is_warning_visible | - | - | - | - | - |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment | Chuẩn Odoo | models/hr_recruitment_stage.py:36 | Có | 1/0 | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_job_stage_act | Recruitment / Applicants Stages | - | [] | {} | hr_recruitment |
| hr_recruitment_stage_act | Stages | tree,kanban,form | - | - | hr_recruitment |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_hr_recruitment_stage | Stages | menu_hr_recruitment_config_jobs | base.group_no_one | hr_recruitment |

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
| `group_hr_recruitment_interviewer` | R--- | hr_recruitment |
| `group_hr_recruitment_user` | R--- | hr_recruitment |
| `group_hr_recruitment_manager` | RWCD | hr_recruitment |
| `xb_hr_recruitment_request.group_user` | R--- | xb_hr_recruitment_request |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `hr_recruitment.group_hr_recruitment_interviewer` | Interviewer | base.group_user |
| `hr_recruitment.group_hr_recruitment_user` | Officer: Manage all applicants | hr.group_hr_user, group_hr_recruitment_interviewer |
| `hr_recruitment.group_hr_recruitment_manager` | Administrator | group_hr_recruitment_user, mail.group_mail_template_editor |
| `hr_recruitment.base.group_user` | - | hr_recruitment.group_applicant_cv_display |
| `xb_hr_recruitment_request.xb_hr_recruitment_request.group_user` | Recruitment Request Users | base.group_user |
| `xb_hr_recruitment_request.hr_recruitment.group_hr_recruitment_user` | - | xb_hr_recruitment_request.group_user |
