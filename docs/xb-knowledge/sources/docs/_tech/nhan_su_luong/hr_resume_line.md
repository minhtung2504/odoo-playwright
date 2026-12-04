# Hồ sơ kỹ thuật: `hr.resume.line`

Mô tả: Resume line of an employee  
Loại: model  
Thuộc tính: _description=Resume line of an employee, _order=line_type_id, date_end desc, date_start desc

## Số liệu

- Trường: 38 (Xboss 31, chuẩn bị sửa 1)
- Hàm: 3 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 4
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr_skills | Chuẩn Odoo | define | models/hr_resume_line.py:7 |
| xb_hr_employee_history | Tùy chỉnh Xboss | extend | models/hr_resume_line.py:5 |
| cc1_hcm | Tùy chỉnh Xboss | extend | models/hr_resume_line.py:5 |
| cc1_hcm_recruitment | Tùy chỉnh Xboss | extend | models/hr_resume_line.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `employee_id` | Many2one | Chuẩn Odoo | True | - | - | - | hr.employee | hr_skills:12 | - |
| - | `name` | Char | Chuẩn bị ghi đè | True | False | - | compute `_compute_name` (lưu) | - | hr_skills:13 | cc1_hcm_recruitment |
| - | `date_start` | Date | Chuẩn Odoo | True | - | - | - | - | hr_skills:14 | - |
| - | `date_end` | Date | Chuẩn Odoo | - | - | - | - | - | hr_skills:15 | - |
| Description | `description` | Text | Chuẩn Odoo | - | - | - | - | - | hr_skills:16 | - |
| Type | `line_type_id` | Many2one | Chuẩn Odoo | - | - | - | - | hr.resume.line.type | hr_skills:17 | - |
| Display Type | `display_type` | Selection | Chuẩn Odoo | - | - | classic | - | `classic` = Classic | hr_skills:20 | - |
| Res ID | `res_id` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_employee_history:8 | - |
| Res Model | `res_model` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_res_model` (lưu) | - | xb_hr_employee_history:9 | - |
| Reclassify Department | `reclassify_department` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_employee_history:11 | - |
| Reclassify Position | `reclassify_position` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_employee_history:12 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `employee_id.company_id` | res.company | cc1_hcm:8 | - |
| - | `line_type_group` | Selection | Tùy chỉnh Xboss | - | - | - | related `line_type_id.line_type_group` | - | cc1_hcm_recruitment:10 | - |
| Partner | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | cc1_hcm_recruitment:13 | - |
| Partner Tax ID | `partner_vat` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_partner_vat` (lưu) | - | cc1_hcm_recruitment:14 | - |
| Reference Name | `reference_name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:17 | - |
| Reference Phone | `reference_phone` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:18 | - |
| Key Achievements | `key_achievements` | Text | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:19 | - |
| Skills Developed | `skills_developed` | Text | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:20 | - |
| University | `university_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.university | cc1_hcm_recruitment:22 | - |
| Major | `major_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.major | cc1_hcm_recruitment:24 | - |
| Degree | `degree_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.recruitment.degree | cc1_hcm_recruitment:25 | - |
| Education System | `education_system` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:28 | - |
| Position | `position` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:29 | - |
| Ranking | `ranking` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:30 | - |
| Verification Link | `verification_link` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:31 | - |
| Project Type | `project_type` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:33 | - |
| Project Scale | `project_scale` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:34 | - |
| Project Category Level | `project_category_level` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:35 | - |
| Project Funding Type | `project_funding_type` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:36 | - |
| Team Size | `project_team_size` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:37 | - |
| Project Responsibilities | `project_responsibilities` | Text | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:38 | - |
| Project Role | `project_role` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:39 | - |
| Is Successful Project | `is_successful_project` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:40 | - |
| Challenges and Solutions | `challenges` | Text | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:41 | - |
| Attachments | `attachment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | ir.attachment | cc1_hcm_recruitment:43 | - |
| - | `reason_leaving` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:44 | - |
| - | `investor` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:45 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | related | employee_id.company_id | - |
| `display_type` | field_default | classic | hr_skills |
| `line_type_group` | related | line_type_id.line_type_group | - |
| `name` | compute | ['line_type_id', 'university_id', 'partner_id'] | cc1_hcm_recruitment |
| `partner_vat` | compute | ['partner_id', 'partner_id.vat'] | cc1_hcm_recruitment |
| `res_model` | compute | ['line_type_id'] | xb_hr_employee_history |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_name` | Có | line_type_id, university_id, partner_id | cc1_hcm_recruitment/models/hr_resume_line.py:48 |
| `res_model` | `_compute_res_model` | Có | line_type_id | xb_hr_employee_history/models/hr_resume_line.py:15 |
| `partner_vat` | `_compute_partner_vat` | Có | partner_id, partner_id.vat | cc1_hcm_recruitment/models/hr_resume_line.py:56 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `date_check` | CHECK ((date_start <= date_end OR date_end IS NULL)) | The start date must be anterior to the end date. | hr_skills/models/hr_resume_line.py:7 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_name`
Decorator: `api.depends('line_type_id', 'university_id', 'partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_resume_line.py:48 | Không | - | name | - | - | - | - | - |

### `_compute_partner_vat`
Decorator: `api.depends('partner_id', 'partner_id.vat')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/hr_resume_line.py:56 | Không | - | partner_vat | - | - | - | - | - |

### `_compute_res_model`
Decorator: `api.depends('line_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_history | Tùy chỉnh Xboss | models/hr_resume_line.py:15 | Không | - | res_model | - | - | - | - | - |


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

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| hr_resume_rule_employee | Resume: employee: read all | [(1, '=', 1)] | ['base.group_user'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | hr_skills |
| hr_resume_rule_employee_hr_user | Resume: HR user: all | [(1, '=', 1)] | ['hr.group_hr_user'] | - | hr_skills |
| hr_skills_rule_employee_update | Resume: employee: create/write/unlink own | [('employee_id.user_id','=',user.id)] | ['base.group_user'] | {'read': 'False'} | hr_skills |
| hr_resume_line_comp_rule | Resume Line - Multi Company Rule | [('company_id', 'in', company_ids + [False])] | - | - | cc1_hcm |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `hr.group_hr_user` | RWCD | hr_skills |
| `base.group_user` | RWCD | hr_skills |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr.group_hr_user` | Officer: Manage all employees | base.group_user |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `hr_recruitment.base.group_user` | - | hr_recruitment.group_applicant_cv_display |
| `xb_hr_recruitment_request.xb_hr_recruitment_request.group_user` | Recruitment Request Users | base.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | cc1_hcm/models/hr_resume_line.py:8 | Trường company_id không có trên view nào đã quét |
