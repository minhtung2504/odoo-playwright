# Hồ sơ kỹ thuật: `hr.advantage.template`

Mô tả: Employee's Advantage Template  
Loại: model  
Kế thừa: `abstract.hr.advantage`, `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Employee's Advantage Template

## Số liệu

- Trường: 8 (Xboss 8, chuẩn bị sửa 0)
- Hàm: 6 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_payroll | Tùy chỉnh Xboss | define | models/hr_advantage_template.py:6 |
| xb_hr_overtime_payroll | Tùy chỉnh Xboss | extend | models/hr_advantage_template.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_payroll:11 | - |
| - | `amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:12 | - |
| Lower Bound | `lower_bound` | Float | Tùy chỉnh Xboss | True | False | - | compute `_compute_bounds` (lưu) | - | xb_hr_payroll:13 | - |
| Upper Bound | `upper_bound` | Float | Tùy chỉnh Xboss | True | False | - | compute `_compute_bounds` (lưu) | - | xb_hr_payroll:16 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | False | - | lambda self: self.env.company | - | res.company | xb_hr_payroll:19 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `company_id.currency_id` | - | xb_hr_payroll:22 | - |
| Job Positions | `job_advantage_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.job.advantage | xb_hr_payroll:23 | - |
| Overtime Base Factor | `overtime_base_factor` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_overtime_payroll:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | field_default | lambda self: self.env.company | xb_hr_payroll |
| `currency_id` | related | company_id.currency_id | - |
| `lower_bound` | compute | ['currency_id', 'amount'] | xb_hr_payroll |
| `upper_bound` | compute | ['currency_id', 'amount'] | xb_hr_payroll |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `lower_bound` | `_compute_bounds` | Có | currency_id, amount | xb_hr_payroll/models/hr_advantage_template.py:45 |
| `upper_bound` | `_compute_bounds` | Có | currency_id, amount | xb_hr_payroll/models/hr_advantage_template.py:45 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_lower_bound` | amount, lower_bound, currency_id | The Lower Bound must be less than or equal to the Monthly Amount | xb_hr_payroll/models/hr_advantage_template.py:29 |
| `_check_upper_bound` | amount, upper_bound, currency_id | The Upper Bound must be greater than or equal to the Monthly Amount | xb_hr_payroll/models/hr_advantage_template.py:37 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Update Contract Advantages | `action_update_contract_advantage` | object | - | hr.group_hr_manager | - | xb_hr_payroll |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_lower_bound`
Decorator: `api.constrains('amount', 'lower_bound', 'currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_advantage_template.py:29 | Không | - | - | - | - | - | The Lower Bound must be less than or equal to the Monthly Amount | - |

### `_check_upper_bound`
Decorator: `api.constrains('amount', 'upper_bound', 'currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_advantage_template.py:37 | Không | - | - | - | - | - | The Upper Bound must be greater than or equal to the Monthly Amount | - |

### `_compute_bounds`
Decorator: `api.depends('currency_id', 'amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_advantage_template.py:45 | Không | - | lower_bound, upper_bound | - | - | - | - | - |

### `_generate_job_position_advantages`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_advantage_template.py:64 | Không | - | advantage_ids | - | - | - | - | - |

### `_update_job_position_advantages`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_advantage_template.py:57 | Không | - | amount | - | - | - | - | - |

### `action_update_contract_advantage`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_advantage_template.py:79 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_advantage_template_action | HR Advantage Templates | - | - | - | xb_hr_payroll |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| hr_advantage_template_menu_action | - | - | - | xb_hr_payroll |

## Báo cáo in

không có

## Cron

không có

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_server_update_job_position_advantages | Update Job Position's Advantages | code | model_hr_advantage_template | xb_hr_payroll |
| action_server_generate_job_position_advantages | Genrate Job Position's Advantages | code | model_hr_advantage_template | xb_hr_payroll |

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| hr_advantage_template_comp_rule | HR Advantage Template multi-company | [('company_id', 'in', company_ids + [False])] | - | - | xb_hr_payroll |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `xb_hr_payroll.group_hr_payroll_user` | RWCD | xb_hr_payroll |
| `hr.group_hr_user` | R--- | xb_hr_payroll |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `hr.group_hr_user` | Officer: Manage all employees | base.group_user |
| `xb_hr_payroll.group_hr_payroll_user` | Officer | xb_hr_payroll.group_hr_payroll_team_leader, hr.group_hr_user, hr_contract.group_hr_contract_employee_manager |
| `xb_hr_overtime_payroll.xb_hr_payroll.group_hr_payroll_user` | - | xb_hr_overtime.group_overtime_officer, hr_contract.group_hr_contract_manager |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Update Contract Advantages

- Điểm vào: Update Contract Advantages (hàm action_update_contract_advantage)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_payroll (models/hr_advantage_template.py:79), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
