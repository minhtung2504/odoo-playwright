# Hồ sơ kỹ thuật: `hr.employee.resignation`

Mô tả: Employee Resignation  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Employee Resignation, _check_company_auto=True

## Số liệu

- Trường: 8 (Xboss 8, chuẩn bị sửa 0)
- Hàm: 10 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 6 (Xboss 6); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 3, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_employee_resign | Tùy chỉnh Xboss | define | models/hr_employee_resignation.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Ref. | `name` | Char | Tùy chỉnh Xboss | True | True | New | - | - | xb_hr_employee_resign:11 | - |
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | True | True | lambda self: self.env.user.employee_id | - | hr.employee | xb_hr_employee_resign:12 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | True | - | draft | - | `draft` = Draft; `submitted` = Submitted; `approved` = Approved; `refused` = Refused; `done` = Done; `cancelled` = Cancelled | xb_hr_employee_resign:14 | - |
| Reason | `reason` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_employee_resign:21 | - |
| Date Resign | `date_resign` | Date | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_employee_resign:22 | - |
| Date Approved | `date_approved` | Datetime | Tùy chỉnh Xboss | - | True | - | - | - | xb_hr_employee_resign:24 | - |
| Plan | `plan_id` | Many2one | Tùy chỉnh Xboss | True | False | - | compute `_compute_plan_id` (lưu) | mail.activity.plan | xb_hr_employee_resign:25 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company | - | res.company | xb_hr_employee_resign:27 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | field_default | lambda self: self.env.company | xb_hr_employee_resign |
| `employee_id` | field_default | lambda self: self.env.user.employee_id | xb_hr_employee_resign |
| `name` | field_default | New | xb_hr_employee_resign |
| `name` | create_override | - | xb_hr_employee_resign |
| `plan_id` | compute | ['employee_id'] | xb_hr_employee_resign |
| `state` | field_default | draft | xb_hr_employee_resign |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `plan_id` | `_compute_plan_id` | Có | employee_id | xb_hr_employee_resign/models/hr_employee_resignation.py:30 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_unlink_if_draft` | - | You may not be able to delete the employee resignation '%s' which is not in Draft state. You may need to set it to Draft first | xb_hr_employee_resign/models/hr_employee_resignation.py:130 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Submit | `action_submit` | object | state != 'draft' | - | - | xb_hr_employee_resign |
| Approve | `action_approve` | object | state != 'submitted' | - | - | xb_hr_employee_resign |
| Refuse | `action_refuse` | object | state != 'submitted' | - | - | xb_hr_employee_resign |
| Set to Draft | `action_draft` | object | state not in ['cancelled','refused'] | - | - | xb_hr_employee_resign |
| Cancel | `action_cancel` | object | state not in ['submitted','approved'] | - | - | xb_hr_employee_resign |
| Done | `action_done` | object | state != 'approved' | hr.group_hr_manager | - | xb_hr_employee_resign |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_plan_id`
Decorator: `api.depends('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_resign | Tùy chỉnh Xboss | models/hr_employee_resignation.py:30 | Không | - | plan_id | - | - | - | - | - |

### `_unlink_if_draft`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_resign | Tùy chỉnh Xboss | models/hr_employee_resignation.py:130 | Không | - | - | - | - | - | You may not be able to delete the employee resignation '%s' which is not in Draft state. You may need to set it to Draft first | - |

### `action_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_resign | Tùy chỉnh Xboss | models/hr_employee_resignation.py:53 | Không | - | - | tạo mail.activity | - | - | You can only approve the resignations that are in either Refused state or Submitted state!; - | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_resign | Tùy chỉnh Xboss | models/hr_employee_resignation.py:83 | Không | - | date_approved, state | - | - | - | You can only cancel the resignations that are in either Approved state or Submitted state! | - |

### `action_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_resign | Tùy chỉnh Xboss | models/hr_employee_resignation.py:93 | Không | - | active, state | - | - | - | You can only set done the resignations that are Approved state! | - |

### `action_done_to_approved`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_resign | Tùy chỉnh Xboss | models/hr_employee_resignation.py:100 | Không | - | state | - | - | - | You can revert Done resignations to Approved state only if the resignations are in Done state! | - |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_resign | Tùy chỉnh Xboss | models/hr_employee_resignation.py:106 | Không | - | state | - | - | - | You can only set draft the resignations that are in Cancelled or Refused state! | - |

### `action_refuse`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_resign | Tùy chỉnh Xboss | models/hr_employee_resignation.py:50 | Không | - | state | - | - | - | - | - |

### `action_submit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_resign | Tùy chỉnh Xboss | models/hr_employee_resignation.py:44 | Không | - | state | - | - | - | You can submit draft resignations only! | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_resign | Tùy chỉnh Xboss | models/hr_employee_resignation.py:113 | Có | 3/0 | name | tạo ? | - | - | - | số CT hr.employee.resignation |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_employee_resignation_action | Employee Resignations | tree,form | [] | {} | xb_hr_employee_resign |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| hr_employee_resignation_menu | Resignations | resignations_root_menu | - | xb_hr_employee_resign |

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
| hr_employee_resignation_rule_company | HR Employee Resignation: Multi Company | [('company_id', 'in', company_ids + [False])] | - | - | xb_hr_employee_resign |

## Số chứng từ

| Mã | Tên | Tiền tố | Số chữ số | Theo kỳ | Module |
|---|---|---|---|---|---|
| hr.employee.resignation | Employee Resignation | RS | 5 | - | xb_hr_employee_resign |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | RWC- | xb_hr_employee_resign |
| `hr.group_hr_user` | RWCD | xb_hr_employee_resign |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `hr.group_hr_user` | Officer: Manage all employees | base.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sensitive_button_no_group | Trung bình | xb_hr_employee_resign/views/hr_employee_resignation_views.xml hr_employee_resignation_form | Nút Approve (action_approve) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_hr_employee_resign/views/hr_employee_resignation_views.xml hr_employee_resignation_form | Nút Set to Draft (action_draft) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_hr_employee_resign/views/hr_employee_resignation_views.xml hr_employee_resignation_form | Nút Cancel (action_cancel) không giới hạn nhóm trên view |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Submit

- Điểm vào: Submit (hàm action_submit)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_employee_resign (models/hr_employee_resignation.py:44), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: You can submit draft resignations only!
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Set to Draft

- Điểm vào: Set to Draft (hàm action_draft)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_employee_resign (models/hr_employee_resignation.py:106), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: You can only set draft the resignations that are in Cancelled or Refused state!
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Done

- Điểm vào: Done (hàm action_done)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_employee_resign (models/hr_employee_resignation.py:93), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: You can only set done the resignations that are Approved state!
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Cancel

- Điểm vào: Cancel (hàm action_cancel)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_employee_resign (models/hr_employee_resignation.py:83), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: You can only cancel the resignations that are in either Approved state or Submitted state!
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Approve

- Điểm vào: Approve (hàm action_approve)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_employee_resign (models/hr_employee_resignation.py:53), Tùy chỉnh Xboss, không gọi super
- Tạo bản ghi: mail.activity
- Báo lỗi: You can only approve the resignations that are in either Refused state or Submitted state!
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Refuse

- Điểm vào: Refuse (hàm action_refuse)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_employee_resign (models/hr_employee_resignation.py:50), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_employee_resign (models/hr_employee_resignation.py:113), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
