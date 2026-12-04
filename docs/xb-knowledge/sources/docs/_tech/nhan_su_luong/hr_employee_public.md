# Hồ sơ kỹ thuật: `hr.employee.public`

Mô tả: Public Employee  
Loại: model  
Kế thừa: `hr.employee.base`  
Thuộc tính: _description=Public Employee, _order=name, _auto=False

## Số liệu

- Trường: 46 (Xboss 13, chuẩn bị sửa 0)
- Hàm: 15 (ghi đè hàm chuẩn 1, ghi đè không gọi super 0)
- Nút: 2 (Xboss 2); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 6, 'Thấp': 7, 'Thông tin': 1}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr | Chuẩn Odoo | define | models/hr_employee_public.py:7 |
| xb_hr_appraisal | Tùy chỉnh Xboss | extend | models/hr_employee_public.py:4 |
| xb_hr_base | Tùy chỉnh Xboss | extend | models/hr_employee_public.py:4 |
| hrr4_hcm | Tùy chỉnh Xboss | extend | models/hr_employee.py:12 |
| xb_hr_employee_birthday | Tùy chỉnh Xboss | extend | models/hr_employee_public.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Chuẩn Odoo | - | True | - | - | - | hr:17 | - |
| - | `active` | Boolean | Chuẩn Odoo | - | True | - | - | - | hr:18 | - |
| - | `department_id` | Many2one | Chuẩn Odoo | - | True | - | - | - | hr:19 | - |
| - | `job_id` | Many2one | Chuẩn Odoo | - | True | - | - | - | hr:20 | - |
| - | `job_title` | Char | Chuẩn Odoo | - | True | - | - | - | hr:21 | - |
| - | `company_id` | Many2one | Chuẩn Odoo | - | True | - | - | - | hr:22 | - |
| - | `address_id` | Many2one | Chuẩn Odoo | - | True | - | - | - | hr:23 | - |
| - | `mobile_phone` | Char | Chuẩn Odoo | - | True | - | - | - | hr:24 | - |
| - | `work_phone` | Char | Chuẩn Odoo | - | True | - | - | - | hr:25 | - |
| - | `work_email` | Char | Chuẩn Odoo | - | True | - | - | - | hr:26 | - |
| - | `work_contact_id` | Many2one | Chuẩn Odoo | - | True | - | - | - | hr:27 | - |
| - | `work_location_id` | Many2one | Chuẩn Odoo | - | True | - | - | - | hr:28 | - |
| - | `user_id` | Many2one | Chuẩn Odoo | - | True | - | - | - | hr:29 | - |
| - | `resource_id` | Many2one | Chuẩn Odoo | - | True | - | - | - | hr:30 | - |
| - | `tz` | Selection | Chuẩn Odoo | - | True | - | - | - | hr:31 | - |
| - | `color` | Integer | Chuẩn Odoo | - | True | - | - | - | hr:32 | - |
| - | `is_manager` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_manager` | - | hr:35 | - |
| Employee | `employee_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_employee_id` | hr.employee | hr:37 | - |
| Direct subordinates | `child_ids` | One2many | Chuẩn Odoo | - | True | - | - | hr.employee.public | hr:39 | - |
| Image | `image_1920` | Image | Chuẩn Odoo | - | - | - | related `employee_id.image_1920` | - | hr:40 | - |
| Image 1024 | `image_1024` | Image | Chuẩn Odoo | - | - | - | related `employee_id.image_1024` | - | hr:41 | - |
| Image 512 | `image_512` | Image | Chuẩn Odoo | - | - | - | related `employee_id.image_512` | - | hr:42 | - |
| Image 256 | `image_256` | Image | Chuẩn Odoo | - | - | - | related `employee_id.image_256` | - | hr:43 | - |
| Image 128 | `image_128` | Image | Chuẩn Odoo | - | - | - | related `employee_id.image_128` | - | hr:44 | - |
| Avatar | `avatar_1920` | Image | Chuẩn Odoo | - | - | - | related `employee_id.avatar_1920` | - | hr:45 | - |
| Avatar 1024 | `avatar_1024` | Image | Chuẩn Odoo | - | - | - | related `employee_id.avatar_1024` | - | hr:46 | - |
| Avatar 512 | `avatar_512` | Image | Chuẩn Odoo | - | - | - | related `employee_id.avatar_512` | - | hr:47 | - |
| Avatar 256 | `avatar_256` | Image | Chuẩn Odoo | - | - | - | related `employee_id.avatar_256` | - | hr:48 | - |
| Avatar 128 | `avatar_128` | Image | Chuẩn Odoo | - | - | - | related `employee_id.avatar_128` | - | hr:49 | - |
| Manager | `parent_id` | Many2one | Chuẩn Odoo | - | True | - | - | hr.employee.public | hr:50 | - |
| Coach | `coach_id` | Many2one | Chuẩn Odoo | - | True | - | - | hr.employee.public | hr:51 | - |
| User's partner | `user_partner_id` | Many2one | Chuẩn Odoo | - | - | - | related `user_id.partner_id` | - | hr:52 | - |
| - | `ongoing_appraisal_count` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_appraisal:7 | - |
| - | `last_appraisal_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_appraisal:8 | - |
| - | `next_appraisal_date` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_manager_only_fields` | - | xb_hr_appraisal:9 | - |
| - | `code` | Char | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_base:7 | - |
| Superiors | `parent_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_managers` | hr.employee.public | xb_hr_base:8 | - |
| Coaches | `coach_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_coach_ids` | hr.employee.public | xb_hr_base:13 | - |
| Joining Date | `start_working_date` | Date | Tùy chỉnh Xboss | - | - | - | related `employee_id.start_working_date` | - | xb_hr_base:18 | - |
| - | `department_sequence` | Integer | Tùy chỉnh Xboss | - | True | - | - | - | hrr4_hcm:15 | - |
| - | `job_sequence` | Integer | Tùy chỉnh Xboss | - | True | - | - | - | hrr4_hcm:16 | - |
| Date of Birth | `birthday` | Date | Tùy chỉnh Xboss | - | True | - | compute `_compute_public_birthday` | - | xb_hr_employee_birthday:7 | - |
| Day of Birth | `dyob` | Integer | Tùy chỉnh Xboss | - | True | - | compute `_compute_public_birthday` | - | xb_hr_employee_birthday:8 | - |
| Month of Birth | `mob` | Integer | Tùy chỉnh Xboss | - | True | - | compute `_compute_public_birthday` | - | xb_hr_employee_birthday:9 | - |
| Year of Birth | `yob` | Integer | Tùy chỉnh Xboss | - | True | - | compute `_compute_public_birthday` | - | xb_hr_employee_birthday:10 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `avatar_1024` | related | employee_id.avatar_1024 | - |
| `avatar_128` | related | employee_id.avatar_128 | - |
| `avatar_1920` | related | employee_id.avatar_1920 | - |
| `avatar_256` | related | employee_id.avatar_256 | - |
| `avatar_512` | related | employee_id.avatar_512 | - |
| `birthday` | compute | ['user_id.is_public_birthday', 'birthday'] | xb_hr_employee_birthday |
| `dyob` | compute | ['user_id.is_public_birthday', 'birthday'] | xb_hr_employee_birthday |
| `employee_id` | compute | - | hr |
| `image_1024` | related | employee_id.image_1024 | - |
| `image_128` | related | employee_id.image_128 | - |
| `image_1920` | related | employee_id.image_1920 | - |
| `image_256` | related | employee_id.image_256 | - |
| `image_512` | related | employee_id.image_512 | - |
| `is_manager` | compute | ['uid', 'parent_id'] | hr |
| `mob` | compute | ['user_id.is_public_birthday', 'birthday'] | xb_hr_employee_birthday |
| `next_appraisal_date` | compute | ['uid'] | hr |
| `start_working_date` | related | employee_id.start_working_date | - |
| `user_partner_id` | related | user_id.partner_id | - |
| `yob` | compute | ['user_id.is_public_birthday', 'birthday'] | xb_hr_employee_birthday |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `is_manager` | `_compute_is_manager` | Không | uid, parent_id | hr/models/hr_employee_public.py:56 |
| `employee_id` | `_compute_employee_id` | Không | - | hr/models/hr_employee_public.py:79 |
| `next_appraisal_date` | `_compute_manager_only_fields` | Không | uid | hr/models/hr_employee_public.py:65 |
| `birthday` | `_compute_public_birthday` | Không | user_id.is_public_birthday, birthday | xb_hr_employee_birthday/models/hr_employee_public.py:13 |
| `dyob` | `_compute_public_birthday` | Không | user_id.is_public_birthday, birthday | xb_hr_employee_birthday/models/hr_employee_public.py:13 |
| `mob` | `_compute_public_birthday` | Không | user_id.is_public_birthday, birthday | xb_hr_employee_birthday/models/hr_employee_public.py:13 |
| `yob` | `_compute_public_birthday` | Không | user_id.is_public_birthday, birthday | xb_hr_employee_birthday/models/hr_employee_public.py:13 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Request Appraisal | `action_send_appraisal_request` | object | parent_user_id != uid and ongoing_appraisal_count != 0 | !xb_hr_appraisal.group_hr_appraisal_user | - | xb_hr_appraisal |
| Request Appraisal | `action_send_appraisal_request` | object | ongoing_appraisal_count != 0 | xb_hr_appraisal.group_hr_appraisal_user | - | xb_hr_appraisal |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_manager_only_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee_public.py:61 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_employee_public.py:11 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_display_name`
Decorator: `api.depends('code', 'name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_base | Tùy chỉnh Xboss | models/hr_employee_public.py:22 | Không | - | - | - | - | - | - | - |

### `_compute_employee_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee_public.py:79 | Không | - | employee_id | - | - | - | - | - |

### `_compute_is_manager`
Decorator: `api.depends_context('uid')`, `api.depends('parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee_public.py:56 | Không | - | is_manager | - | - | - | - | - |

### `_compute_manager_only_fields`
Decorator: `api.depends_context('uid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee_public.py:65 | Không | - | - | - | - | 1 | - | gọi _get_manager_only_fields |

### `_compute_public_birthday`
Decorator: `api.depends('user_id.is_public_birthday', 'birthday')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_birthday | Tùy chỉnh Xboss | models/hr_employee_public.py:13 | Không | - | birthday, dyob, mob, yob | - | - | 1 | - | - |

### `_get_domain_public_birthday_employees`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_birthday | Tùy chỉnh Xboss | models/hr_employee_public.py:28 | Không | - | - | - | - | - | - | - |

### `_get_fields`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee_public.py:84 | Không | - | - | - | - | - | - | - |

### `_search_birthday`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_birthday | Tùy chỉnh Xboss | models/hr_employee_public.py:34 | Không | - | - | - | - | 1 | - | gọi _get_domain_public_birthday_employees |

### `_search_dyob`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_birthday | Tùy chỉnh Xboss | models/hr_employee_public.py:52 | Không | - | - | - | - | 1 | - | gọi _get_domain_public_birthday_employees |

### `_search_employee_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee_public.py:76 | Không | - | - | - | - | - | - | - |

### `_search_mob`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_birthday | Tùy chỉnh Xboss | models/hr_employee_public.py:40 | Không | - | - | - | - | 1 | - | gọi _get_domain_public_birthday_employees |

### `_search_next_appraisal_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_employee_public.py:14 | Không | - | - | - | - | 1 | - | - |

### `_search_yob`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_birthday | Tùy chỉnh Xboss | models/hr_employee_public.py:46 | Không | - | - | - | - | 1 | - | gọi _get_domain_public_birthday_employees |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | models/hr_employee_public.py:87 | Không | - | - | - | 1 | - | - | gọi _get_fields |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_employee_public_action | Employees | kanban,tree,form | [] | {'chat_icon': True} | hr |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_hr_employee | Directory | menu_hr_root | - | hr |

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
| hr_employee_public_comp_rule | Employee multi company rule | [('company_id', 'in', company_ids + [False])] | - | - | hr |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | hr |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | xb_hr_appraisal/models/hr_employee_public.py:14 _search_next_appraisal_date | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_employee_birthday/models/hr_employee_public.py:13 _compute_public_birthday | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_employee_birthday/models/hr_employee_public.py:34 _search_birthday | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_employee_birthday/models/hr_employee_public.py:40 _search_mob | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_employee_birthday/models/hr_employee_public.py:46 _search_yob | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_employee_birthday/models/hr_employee_public.py:52 _search_dyob | Chạy quyền hệ thống (1 chỗ) |
| field_not_on_view | Thấp | xb_hr_appraisal/models/hr_employee_public.py:8 | Trường last_appraisal_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_base/models/hr_employee_public.py:7 | Trường code không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_base/models/hr_employee_public.py:8 | Trường parent_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_base/models/hr_employee_public.py:13 | Trường coach_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_base/models/hr_employee_public.py:18 | Trường start_working_date không có trên view nào đã quét |
| field_not_on_view | Thấp | hrr4_hcm/models/hr_employee.py:15 | Trường department_sequence không có trên view nào đã quét |
| field_not_on_view | Thấp | hrr4_hcm/models/hr_employee.py:16 | Trường job_sequence không có trên view nào đã quét |
| overrides_core | Thông tin | xb_hr_appraisal/models/hr_employee_public.py:11 _get_manager_only_fields | Ghi đè hàm chuẩn Odoo |

## Cần xác nhận kỹ thuật

- Module trùng tên trong source (bản Xboss được chọn nếu có): {"hrr4_hcm": ["/Users/macmini/Documents/Code/xboss-odoo/cc1/hrr4_hcm", "/Users/macmini/Documents/Code/xboss-odoo/pms-scm-frm/hrr4_hcm"]}
