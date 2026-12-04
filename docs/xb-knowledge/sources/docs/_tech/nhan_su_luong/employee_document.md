# Hồ sơ kỹ thuật: `employee.document`

Mô tả: Employee Document  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Employee Document

## Số liệu

- Trường: 20 (Xboss 20, chuẩn bị sửa 0)
- Hàm: 16 (ghi đè hàm chuẩn 0, ghi đè không gọi super 1)
- Nút: 1 (Xboss 1); báo cáo 0; cron 1; record rule 4
- Phát hiện: {'Cao': 1, 'Trung bình': 1, 'Thấp': 3, 'Thông tin': 1}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_employee_documents | Tùy chỉnh Xboss | define | models/employee_document.py:6 |
| cc1_hcm_document | Tùy chỉnh Xboss | extend | models/employee_document.py:6 |
| cc1_hcm_recruitment | Tùy chỉnh Xboss | extend | models/employee_document.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Doc. Number | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_employee_documents:11 | - |
| Being kept by | `kept_by` | Selection | Tùy chỉnh Xboss | True | - | employee | - | `employee` = Employee; `company` = The Company | xb_employee_documents:13 | - |
| Document Manager | `user_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.user | - | res.users | xb_employee_documents:18 | - |
| Document Type | `type_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | employee.document.type | xb_employee_documents:21 | - |
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | False | - | - | - | hr.employee | xb_employee_documents:22 | cc1_hcm_recruitment |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_company_id` (lưu) | res.company | xb_employee_documents:23 | cc1_hcm_recruitment |
| - | `department_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_department_id` (lưu) | hr.department | xb_employee_documents:24 | cc1_hcm_recruitment |
| Issue Date | `issue_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_employee_documents:25 | - |
| Expiration Date | `expire_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_employee_documents:26 | - |
| Days to Notify | `days_to_notify` | Integer | Tùy chỉnh Xboss | True | - | 0 | - | - | xb_employee_documents:27 | - |
| Date to notify | `date_to_notify` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_date_to_notify` (lưu) | - | xb_employee_documents:31 | - |
| Issued By | `issued_by` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_employee_documents:35 | - |
| Place of Issue | `place_of_issue` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_employee_documents:36 | - |
| Notes | `notes` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_employee_documents:37 | - |
| PDF | `pdf` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | xb_employee_documents:38 | - |
| Image 1 | `image1` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | xb_employee_documents:39 | - |
| Image 2 | `image2` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | xb_employee_documents:40 | - |
| Return Upon Termination | `return_upon_termination` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_employee_documents:41 | - |
| Has Scanned Document attached | `has_scanned_doc` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_has_scanned_doc` (lưu) | - | xb_employee_documents:45 | - |
| Applicant | `applicant_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.applicant | cc1_hcm_recruitment:15 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | compute | ['employee_id', 'applicant_id', 'employee_id.company_id', 'applicant_id.company_id'] | cc1_hcm_recruitment |
| `date_to_notify` | compute | ['expire_date', 'days_to_notify'] | xb_employee_documents |
| `days_to_notify` | field_default | - | xb_employee_documents |
| `days_to_notify` | onchange | ['type_id'] | xb_employee_documents _onchage_type_id |
| `department_id` | compute | ['employee_id', 'applicant_id', 'employee_id.department_id', 'applicant_id.department_id'] | cc1_hcm_recruitment |
| `employee_id` | action_context | active_id | xb_employee_documents action_employee_document_context |
| `has_scanned_doc` | compute | ['pdf', 'image1', 'image2'] | xb_employee_documents |
| `kept_by` | field_default | employee | xb_employee_documents |
| `kept_by` | onchange | ['type_id'] | xb_employee_documents _onchage_type_id |
| `place_of_issue` | onchange | ['issued_by'] | xb_employee_documents _onchange_issued_by |
| `return_upon_termination` | onchange | ['kept_by'] | xb_employee_documents _onchange_kept_by |
| `return_upon_termination` | onchange | ['type_id'] | xb_employee_documents _onchage_type_id |
| `user_id` | field_default | lambda self: self.env.user | xb_employee_documents |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_kept_by` | kept_by | return_upon_termination | xb_employee_documents/models/employee_document.py:83 |
| `_onchange_issued_by` | issued_by | place_of_issue | xb_employee_documents/models/employee_document.py:88 |
| `_onchage_type_id` | type_id | days_to_notify, kept_by, return_upon_termination | xb_employee_documents/models/employee_document.py:101 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `company_id` | `_compute_company_id` | Có | employee_id, applicant_id, employee_id.company_id, applicant_id.company_id | cc1_hcm_recruitment/models/employee_document.py:31 |
| `department_id` | `_compute_department_id` | Có | employee_id, applicant_id, employee_id.department_id, applicant_id.department_id | cc1_hcm_recruitment/models/employee_document.py:36 |
| `date_to_notify` | `_compute_date_to_notify` | Có | expire_date, days_to_notify | xb_employee_documents/models/employee_document.py:114 |
| `has_scanned_doc` | `_compute_has_scanned_doc` | Có | pdf, image1, image2 | xb_employee_documents/models/employee_document.py:109 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_issue_date_and_expire_date` | issue_date, expire_date | Issue date must be before Expire date | xb_employee_documents/models/employee_document.py:69 |
| `_check_owner_cannot_return_to_himself` | kept_by, return_upon_termination | Invalid action! This document %s cannot be returned to the owner while it is already being kept by the owner. | xb_employee_documents/models/employee_document.py:76 |
| `_unlink_except_employee` | - | You cannot delete a document that is linked to a user or employee. | cc1_hcm_document/models/employee_document.py:10 |
| `_check_required_employee_or_applicant` | employee_id, applicant_id | This document must be linked to at least one: an employee or an applicant. | cc1_hcm_recruitment/models/employee_document.py:41 |
| SQL `emplyee_doc_type_doc_name_uniq` | unique(name, type_id, employee_id) | The document number must be unique per document type per employee! | xb_employee_documents/models/employee_document.py:6 |
| SQL `applicant_doc_type_doc_name_uniq` | unique(name, type_id, applicant_id) | The document number must be unique per document type per applicant! | cc1_hcm_recruitment/models/employee_document.py:5 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Return to owner | `action_return_to_owner` | object | not return_upon_termination or kept_by == 'employee' | hr.group_hr_user | - | xb_employee_documents |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_display_name`
Decorator: `api.depends('type_id', 'employee_id', 'applicant_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_employee_documents | Tùy chỉnh Xboss | models/employee_document.py:55 | Không | - | - | - | - | - | - | - |
| 2 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/employee_document.py:26 | Không | - | - | - | - | - | - | - |

### `_check_issue_date_and_expire_date`
Decorator: `api.constrains('issue_date', 'expire_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_employee_documents | Tùy chỉnh Xboss | models/employee_document.py:69 | Không | - | - | - | - | - | Issue date must be before Expire date | - |

### `_check_owner_cannot_return_to_himself`
Decorator: `api.constrains('kept_by', 'return_upon_termination')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_employee_documents | Tùy chỉnh Xboss | models/employee_document.py:76 | Không | - | - | - | - | - | Invalid action! This document %s cannot be returned to the owner while it is already being kept by the owner. | - |

### `_check_required_employee_or_applicant`
Decorator: `api.constrains('employee_id', 'applicant_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/employee_document.py:41 | Không | - | - | - | - | - | This document must be linked to at least one: an employee or an applicant. | - |

### `_compute_company_id`
Decorator: `api.depends('employee_id', 'applicant_id', 'employee_id.company_id', 'applicant_id.company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/employee_document.py:31 | Không | - | company_id | - | - | - | - | - |

### `_compute_date_to_notify`
Decorator: `api.depends('expire_date', 'days_to_notify')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_employee_documents | Tùy chỉnh Xboss | models/employee_document.py:114 | Không | - | date_to_notify | - | - | - | - | - |

### `_compute_department_id`
Decorator: `api.depends('employee_id', 'applicant_id', 'employee_id.department_id', 'applicant_id.department_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/employee_document.py:36 | Không | - | department_id | - | - | - | - | - |

### `_compute_has_scanned_doc`
Decorator: `api.depends('pdf', 'image1', 'image2')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_employee_documents | Tùy chỉnh Xboss | models/employee_document.py:109 | Không | - | has_scanned_doc | - | - | - | - | - |

### `_onchage_type_id`
Decorator: `api.onchange('type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_employee_documents | Tùy chỉnh Xboss | models/employee_document.py:101 | Không | - | days_to_notify, kept_by, return_upon_termination | - | - | - | - | - |

### `_onchange_issued_by`
Decorator: `api.onchange('issued_by')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_employee_documents | Tùy chỉnh Xboss | models/employee_document.py:88 | Không | - | place_of_issue | - | - | - | - | - |

### `_onchange_kept_by`
Decorator: `api.onchange('kept_by')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_employee_documents | Tùy chỉnh Xboss | models/employee_document.py:83 | Không | - | return_upon_termination | - | - | - | - | - |

### `_unlink_except_employee`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_document | Tùy chỉnh Xboss | models/employee_document.py:10 | Không | - | - | - | - | - | You cannot delete a document that is linked to a user or employee. | - |

### `action_return_to_owner`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_employee_documents | Tùy chỉnh Xboss | models/employee_document.py:131 | Không | - | kept_by, return_upon_termination | - | - | - | Invalid action. The document %s is already being kept by the employee; The document %s cannot be set to be kept by Employee as there is no need return back to the employee | - |

### `action_send_expiry_notification`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_employee_documents | Tùy chỉnh Xboss | models/employee_document.py:126 | Không | - | - | - | - | - | - | ref xb_employee_documents.email_template_doc_expire_notif |

### `cron_notify_expire_docs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_employee_documents | Tùy chỉnh Xboss | models/employee_document.py:121 | Không | - | - | - | - | - | - | - |

### `name_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_employee_documents | Tùy chỉnh Xboss | models/employee_document.py:60 | Không | - | - | - | - | - | - | **ghi đè không super** |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_employee_document | Employee Document | tree,form | - | - | xb_employee_documents |
| action_employee_document_context | Employee Document | tree,form | - | {'search_default_employee_id': active_id, 'default_employee_id': active_id} | xb_employee_documents |
| action_applicant_document | Applicant Documents | kanban,tree,form | [('applicant_id', '!=', False)] | {'from_applicant': True} | cc1_hcm_recruitment |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| employee_document_menu | Employee Documents | hr.menu_hr_employee_payroll | base.group_user | xb_employee_documents |

## Báo cáo in

không có

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| ir_cron_scheduler_send_email | Post Notif. of Expire HR Docs | 1 days | True | model.cron_notify_expire_docs() | xb_employee_documents |

## Hành động tự động

không có

## Server action

không có

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| email_template_doc_expire_notif | Employee Document Expire Notif. - Post | {{object.type_id.name}} '{{object.name}}' is about to expire | - | {{object.user_id.partner_id.id}} | xb_employee_documents |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| rule_employee_doc_multi_comp | Employee Document multi-company | [('company_id', 'in', company_ids + [False])] | - | - | xb_employee_documents |
| employee_document_rule | Personal Employee Documents | [('employee_id.user_id.id','=',user.id)] | ['base.group_user'] | {'read': '1', 'write': '1', 'create': '1', 'unlink': '0'} | xb_employee_documents |
| employee_document_rule_officer | All Employee Documents | [(1,'=',1)] | ['hr.group_hr_user'] | {'read': '1', 'write': '1', 'create': '1', 'unlink': '1'} | xb_employee_documents |
| applicant_document_rule_officer | All Applicant Documents | [('applicant_id', '!=', False)] | ['hr_recruitment.group_hr_recruitment_user'] | {'read': '1', 'write': '1', 'create': '1', 'unlink': '1'} | cc1_hcm_recruitment |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | RWC- | xb_employee_documents |
| `hr.group_hr_user` | RWCD | xb_employee_documents |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr.group_hr_user` | Officer: Manage all employees | base.group_user |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `hr_recruitment.group_hr_recruitment_user` | Officer: Manage all applicants | hr.group_hr_user, group_hr_recruitment_interviewer |
| `hr_recruitment.base.group_user` | - | hr_recruitment.group_applicant_cv_display |
| `xb_hr_recruitment_request.xb_hr_recruitment_request.group_user` | Recruitment Request Users | base.group_user |
| `xb_hr_recruitment_request.hr_recruitment.group_hr_recruitment_user` | - | xb_hr_recruitment_request.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | xb_employee_documents/models/employee_document.py:60 name_search | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| env_ref | Trung bình | xb_employee_documents/models/employee_document.py:126 action_send_expiry_notification | Tham chiếu cứng: xb_employee_documents.email_template_doc_expire_notif |
| field_not_on_view | Thấp | xb_employee_documents/models/employee_document.py:23 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_employee_documents/models/employee_document.py:24 | Trường department_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_employee_documents/models/employee_document.py:45 | Trường has_scanned_doc không có trên view nào đã quét |
| cron | Thông tin | xb_employee_documents/data/scheduler_data.xml | Cron Post Notif. of Expire HR Docs (1 days) |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Return to owner

- Điểm vào: Return to owner (hàm action_return_to_owner)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_employee_documents (models/employee_document.py:131), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: Invalid action. The document %s is already being kept by the employee; The document %s cannot be set to be kept by Employee as there is no need return back to the employee
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
