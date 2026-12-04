# Hồ sơ kỹ thuật: `hr.departure.wizard`

Mô tả: Departure Wizard  
Loại: transient  
Thuộc tính: _description=Departure Wizard

## Số liệu

- Trường: 12 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 4 (ghi đè hàm chuẩn 1, ghi đè không gọi super 0)
- Nút: 2 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 4, 'Thấp': 0, 'Thông tin': 4}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr | Chuẩn Odoo | define | wizard/hr_departure_wizard.py:7 |
| hr_contract | Chuẩn Odoo | extend | wizard/hr_departure_wizard.py:8 |
| hr_holidays | Chuẩn Odoo | extend | wizard/hr_departure_wizard.py:9 |
| xb_hr_appraisal | Tùy chỉnh Xboss | extend | wizard/hr_departure_wizard.py:7 |
| xb_planning | Tùy chỉnh Xboss | extend | wizard/hr_departure_wizard.py:8 |
| cc1_hcm | Tùy chỉnh Xboss | extend | wizard/hr_departure_wizard.py:5 |
| xb_mysign_hcm | Tùy chỉnh Xboss | extend | models/hr_departure_wizard.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `departure_reason_id` | Many2one | Chuẩn Odoo | True | - | lambda self: self.env['hr.departure.reason'].search([], limit=1) | - | hr.departure.reason | hr:20 | - |
| Additional Information | `departure_description` | Html | Chuẩn Odoo | - | - | - | - | - | hr:21 | - |
| Departure Date | `departure_date` | Date | Chuẩn Odoo | True | - | _get_default_departure_date | - | - | hr:22 | - |
| Employee | `employee_id` | Many2one | Chuẩn Odoo | True | - | lambda self: self.env.context.get('active_id', None) | - | hr.employee | hr:23 | - |
| Set Contract End Date | `set_date_end` | Boolean | Chuẩn Odoo | - | - | lambda self: self.env.user.user_has_groups('hr_contract.group_hr_contract_manager') | - | - | hr_contract:20 | - |
| Cancel Future Time Off | `cancel_leaves` | Boolean | Chuẩn Odoo | - | - | True | - | - | hr_holidays:12 | - |
| Archive Employee Allocations | `archive_allocation` | Boolean | Chuẩn Odoo | - | - | True | - | - | hr_holidays:14 | - |
| Cancel Future Appraisals | `cancel_appraisal` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_hr_appraisal:10 | - |
| - | `cancel_onboarding` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm:8 | - |
| Mail Template Cancel Onboarding | `cancel_onboarding_mail_template_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | mail.template | cc1_hcm:9 | - |
| Employees | `employee_ids` | Many2many | Tùy chỉnh Xboss | - | - | lambda self: self.env.context.get('active_ids', []) | - | hr.employee | cc1_hcm:10 | - |
| - | `archive_user` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | cc1_hcm:12 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `archive_allocation` | field_default | True | hr_holidays |
| `archive_user` | field_default | True | cc1_hcm |
| `cancel_appraisal` | field_default | True | xb_hr_appraisal |
| `cancel_leaves` | field_default | True | hr_holidays |
| `departure_date` | field_default | _get_default_departure_date | hr |
| `departure_reason_id` | field_default | lambda self: self.env['hr.departure.reason'].search([], limit=1) | hr |
| `employee_id` | field_default | lambda self: self.env.context.get('active_id', None) | hr |
| `employee_ids` | field_default | lambda self: self.env.context.get('active_ids', []) | cc1_hcm |
| `set_date_end` | field_default | lambda self: self.env.user.user_has_groups('hr_contract.group_hr_contract_manager') | hr_contract |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Apply | `action_register_departure` | object | - | - | - | hr |
| Apply | `action_register_departure_for_multiple_employees` | object | not employee_ids | - | - | cc1_hcm |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `action_register_departure`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | wizard/hr_departure_wizard.py:28 | Không | - | departure_date, departure_description, departure_reason_id | - | - | - | - | - |
| 2 | hr_contract | Chuẩn Odoo | wizard/hr_departure_wizard.py:23 | Có | 2/1 | date_end, state | - | - | 3 | Departure date can't be earlier than the start date of current contract. | - |
| 3 | hr_holidays | Chuẩn Odoo | wizard/hr_departure_wizard.py:17 | Có | 0/2 | - | - | - | - | - | - |
| 4 | xb_hr_appraisal | Tùy chỉnh Xboss | wizard/hr_departure_wizard.py:13 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |
| 5 | xb_planning | Tùy chỉnh Xboss | wizard/hr_departure_wizard.py:11 | Có | 0/3 | - | - | - | 1 | - | ghi đè chuẩn |
| 6 | cc1_hcm | Tùy chỉnh Xboss | wizard/hr_departure_wizard.py:14 | Có | 4/2 | - | - | - | 3 | User not found; The user %s is used for multiple companies and cannot be archived this way. Please proceed manually. | ghi đè chuẩn; send_mail |
| 7 | xb_mysign_hcm | Tùy chỉnh Xboss | models/hr_departure_wizard.py:7 | Có | 0/3 | - | - | - | 1 | - | ghi đè chuẩn |

### `_get_employee_departure_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | wizard/hr_departure_wizard.py:11 | Không | - | - | - | - | - | - | - |
| 2 | hr_contract | Chuẩn Odoo | wizard/hr_departure_wizard.py:11 | Có | 4/0 | - | - | - | - | - | - |

### `_get_default_departure_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr | Chuẩn Odoo | wizard/hr_departure_wizard.py:14 | Không | - | - | - | - | - | - | gọi _get_employee_departure_date |

### `action_register_departure_for_multiple_employees`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm | Tùy chỉnh Xboss | wizard/hr_departure_wizard.py:50 | Không | - | employee_id | - | - | - | - | gọi action_register_departure |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_departure_wizard_action | Register Departure | form | - | - | hr |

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

không có

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `hr.group_hr_user` | RWC- | hr |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `hr.group_hr_user` | Officer: Manage all employees | base.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | xb_planning/wizard/hr_departure_wizard.py:11 action_register_departure | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_hcm/wizard/hr_departure_wizard.py:14 action_register_departure | Chạy quyền hệ thống (3 chỗ) |
| sudo | Trung bình | xb_mysign_hcm/models/hr_departure_wizard.py:7 action_register_departure | Chạy quyền hệ thống (1 chỗ) |
| stacked_overrides | Trung bình | action_register_departure | 4 module Xboss lần lượt ghi đè hàm này (xb_hr_appraisal, xb_planning, cc1_hcm, xb_mysign_hcm); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| overrides_core | Thông tin | xb_hr_appraisal/wizard/hr_departure_wizard.py:13 action_register_departure | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_planning/wizard/hr_departure_wizard.py:11 action_register_departure | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_hcm/wizard/hr_departure_wizard.py:14 action_register_departure | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_mysign_hcm/models/hr_departure_wizard.py:7 action_register_departure | Ghi đè hàm chuẩn Odoo |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: oris_hub

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Apply

- Điểm vào: Apply (hàm action_register_departure)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. hr (wizard/hr_departure_wizard.py:28), Chuẩn Odoo, không gọi super
  2. hr_contract (wizard/hr_departure_wizard.py:23), Chuẩn Odoo, gọi super
  3. hr_holidays (wizard/hr_departure_wizard.py:17), Chuẩn Odoo, gọi super
  4. xb_hr_appraisal (wizard/hr_departure_wizard.py:13), Tùy chỉnh Xboss, gọi super
  5. xb_planning (wizard/hr_departure_wizard.py:11), Tùy chỉnh Xboss, gọi super
  6. cc1_hcm (wizard/hr_departure_wizard.py:14), Tùy chỉnh Xboss, gọi super
  7. xb_mysign_hcm (models/hr_departure_wizard.py:7), Tùy chỉnh Xboss, gọi super
- Trường được gán: departure_date; departure_description; departure_reason_id
- Báo lỗi: Departure date can't be earlier than the start date of current contract.; User not found; The user %s is used for multiple companies and cannot be archived this way. Please proceed manually.
- Tác động phụ: send_mail
- Chạy quyền hệ thống (sudo) ở: hr_contract:23, xb_planning:11, cc1_hcm:14, xb_mysign_hcm:7
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Apply

- Điểm vào: Apply (hàm action_register_departure_for_multiple_employees)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. cc1_hcm (wizard/hr_departure_wizard.py:50), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: action_register_departure
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
