# Hồ sơ kỹ thuật: `project.work.package`

Mô tả: Work Packages  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`, `portal.mixin`  
Thuộc tính: _description=Work Packages, _order=id desc

## Số liệu

- Trường: 10 (Xboss 10, chuẩn bị sửa 0)
- Hàm: 7 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 8 (Xboss 8); báo cáo 1; cron 0; record rule 3
- Phát hiện: {'Cao': 0, 'Trung bình': 7, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| job_costing_work_package | Tùy chỉnh Xboss | define | models/project_work_package.py:9 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | job_costing_work_package:15 | - |
| Date | `date` | Date | Tùy chỉnh Xboss | True | - | fields.date.today() | - | - | job_costing_work_package:20 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | True | lambda self: self.env.company | - | res.company | job_costing_work_package:26 | - |
| Responsible User | `user_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.user.id | - | res.users | job_costing_work_package:34 | - |
| Project | `project_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | project.project | job_costing_work_package:41 | - |
| Work Package Lines | `task_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | project.task | job_costing_work_package:47 | - |
| Number | `number` | Char | Tùy chỉnh Xboss | - | True | - | - | - | job_costing_work_package:52 | - |
| Customer | `partner_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | res.partner | job_costing_work_package:57 | - |
| Stage | `state` | Selection | Tùy chỉnh Xboss | - | - | draft | - | `draft` = Draft; `confirm` = Confirmed; `sent` = Sent; `cancel` = Cancelled | job_costing_work_package:63 | - |
| Internal Notes | `internal_notes` | Text | Tùy chỉnh Xboss | - | - | - | - | - | job_costing_work_package:73 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | field_default | lambda self: self.env.company | job_costing_work_package |
| `date` | field_default | fields.date.today() | job_costing_work_package |
| `number` | create_override | - | job_costing_work_package |
| `partner_id` | onchange | ['project_id'] | job_costing_work_package _onchange_custom_project_customer |
| `state` | field_default | draft | job_costing_work_package |
| `user_id` | field_default | lambda self: self.env.user.id | job_costing_work_package |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_custom_project_customer` | project_id | partner_id | job_costing_work_package/models/project_work_package.py:78 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Send by Email | `action_send` | object | states=draft,confirm | - | - | job_costing_work_package |
| Confirm | `action_confirm` | object | states=draft | - | - | job_costing_work_package |
| Cancel | `action_cancel` | object | states=draft | - | - | job_costing_work_package |
| Reset to Draft | `action_draft` | object | states=sent,confirm,cancel | - | - | job_costing_work_package |
| Send by Email | `action_send` | object | state not in ('draft','confirm') | - | - | job_costing_work_package |
| Confirm | `action_confirm` | object | state not in 'draft' | - | - | job_costing_work_package |
| Cancel | `action_cancel` | object | state not in 'draft' | - | - | job_costing_work_package |
| Reset to Draft | `action_draft` | object | state not in ('sent','confirm','cancel') | - | - | job_costing_work_package |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_onchange_custom_project_customer`
Decorator: `api.onchange('project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_work_package | Tùy chỉnh Xboss | models/project_work_package.py:78 | Không | - | partner_id | - | - | - | - | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_work_package | Tùy chỉnh Xboss | models/project_work_package.py:93 | Không | - | state | - | - | - | - | - |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_work_package | Tùy chỉnh Xboss | models/project_work_package.py:83 | Không | - | state | - | - | - | - | - |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_work_package | Tùy chỉnh Xboss | models/project_work_package.py:88 | Không | - | state | - | - | - | - | - |

### `action_send`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_work_package | Tùy chỉnh Xboss | models/project_work_package.py:115 | Không | - | state | - | - | - | - | ref job_costing_work_package.email_work_packages_templates_custom_new,mail.email_compose_message_wizard_form; mở mail.compose.message |

### `create`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_work_package | Tùy chỉnh Xboss | models/project_work_package.py:105 | Có | 2/0 | number | tạo ? | - | - | - | số CT project.work.sequence |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_work_package | Tùy chỉnh Xboss | models/project_work_package.py:98 | Có | 1/0 | - | - | - | - | You can not delete record which is not in draft state. | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| project_work_pacakges_action_custom | Work Packages | tree,form | - | - | job_costing_work_package |
| project_work_pacakges_action_custom | Work Packages | tree,form | - | - | job_costing_work_package |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_project_work_package | Work Packages | odoo_job_costing_management.menu_job_cost_orders | - | job_costing_work_package |
| menu_project_work_package | Work Packages | odoo_job_costing_management.menu_job_cost_orders | - | job_costing_work_package |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| report_work_package | Work Package | qweb-pdf | job_costing_work_package.report_project_work_template | - | job_costing_work_package |

## Cron

không có

## Hành động tự động

không có

## Server action

không có

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| email_work_packages_templates_custom_new | Project Work Packages - Send by Email | Project Work Packages - {{object.number}} - {{object.name}} | {{object.partner_id.email}} | - | job_costing_work_package |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| work_packages_project_manager | Project Manager - Work Packages | [(1, '=', 1)] | ['project.group_project_manager'] | - | job_costing_work_package |
| work_packages_project_user | Project User - Work Packages | [('user_id', '=', user.id)] | ['project.group_project_user'] | - | job_costing_work_package |
| job_costing_work_multi_comp_rule | Job Costing Work multi-company | ['\|', ('company_id', '=', False), ('company_id', 'in', company_ids)] | - | - | job_costing_work_package |

## Số chứng từ

| Mã | Tên | Tiền tố | Số chữ số | Theo kỳ | Module |
|---|---|---|---|---|---|
| project.work.sequence | Project Work Sequence | JOB/PACKAGE/ | 4 | - | job_costing_work_package |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `project.group_project_user` | RWCD | job_costing_work_package |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `project.group_project_user` | User | base.group_user |
| `project.group_project_manager` | Administrator | group_project_user, mail.group_mail_template_editor |
| `hr_timesheet.project.group_project_manager` | - | hr_timesheet.group_hr_timesheet_approver |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| env_ref | Trung bình | job_costing_work_package/models/project_work_package.py:115 action_send | Tham chiếu cứng: job_costing_work_package.email_work_packages_templates_custom_new, mail.email_compose_message_wizard_form |
| sensitive_button_no_group | Trung bình | job_costing_work_package/views/project_work_package.xml project_work_package_form_view_custom_1 | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | job_costing_work_package/views/project_work_package.xml project_work_package_form_view_custom_1 | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | job_costing_work_package/views/project_work_package.xml project_work_package_form_view_custom_1 | Nút Reset to Draft (action_draft) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | job_costing_work_package/views/project_work_package_new.xml project_work_package_form_view_custom_1 | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | job_costing_work_package/views/project_work_package_new.xml project_work_package_form_view_custom_1 | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | job_costing_work_package/views/project_work_package_new.xml project_work_package_form_view_custom_1 | Nút Reset to Draft (action_draft) không giới hạn nhóm trên view |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Send by Email

- Điểm vào: Send by Email (hàm action_send)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. job_costing_work_package (models/project_work_package.py:115), Tùy chỉnh Xboss, không gọi super
- Trường được gán: state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Reset to Draft

- Điểm vào: Reset to Draft (hàm action_draft)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. job_costing_work_package (models/project_work_package.py:88), Tùy chỉnh Xboss, không gọi super
- Trường được gán: state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Confirm

- Điểm vào: Confirm (hàm action_confirm)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. job_costing_work_package (models/project_work_package.py:83), Tùy chỉnh Xboss, không gọi super
- Trường được gán: state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Cancel

- Điểm vào: Cancel (hàm action_cancel)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. job_costing_work_package (models/project_work_package.py:93), Tùy chỉnh Xboss, không gọi super
- Trường được gán: state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Xóa

- Điểm vào: Xóa (hàm unlink)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. job_costing_work_package (models/project_work_package.py:98), Tùy chỉnh Xboss, gọi super
- Báo lỗi: You can not delete record which is not in draft state.
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. job_costing_work_package (models/project_work_package.py:105), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
