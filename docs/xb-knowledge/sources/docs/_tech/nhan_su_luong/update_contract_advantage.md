# Hồ sơ kỹ thuật: `update.contract.advantage`

Mô tả: Update Contract Advantages  
Loại: transient  
Thuộc tính: _description=Update Contract Advantages

## Số liệu

- Trường: 5 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_payroll | Tùy chỉnh Xboss | define | wizard/update_contract_advantage.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Advantage | `template_id` | Many2one | Tùy chỉnh Xboss | True | True | - | - | hr.advantage.template | xb_hr_payroll:8 | - |
| Contracts | `contract_ids` | Many2many | Tùy chỉnh Xboss | True | - | - | - | hr.contract | xb_hr_payroll:9 | - |
| Amount | `amount` | Monetary | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_payroll:11 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `template_id.currency_id` | - | xb_hr_payroll:12 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.company | - | res.company | xb_hr_payroll:13 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | field_default | lambda self: self.env.company | xb_hr_payroll |
| `currency_id` | related | template_id.currency_id | - |
| `teamplate_id` | action_context | active_id | xb_hr_payroll update_contract_advantage_action |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm | `action_confirm` | object | - | - | - | xb_hr_payroll |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | wizard/update_contract_advantage.py:15 | Không | - | amount | tạo hr.contract.advantage | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| update_contract_advantage_action | Update Contract Advantage | form | - | {'default_teamplate_id': active_id} | xb_hr_payroll |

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
| `xb_hr_payroll.group_hr_payroll_user` | RWC- | xb_hr_payroll |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_hr_payroll.group_hr_payroll_user` | Officer | xb_hr_payroll.group_hr_payroll_team_leader, hr.group_hr_user, hr_contract.group_hr_contract_employee_manager |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sensitive_button_no_group | Trung bình | xb_hr_payroll/wizard/update_contract_advantage_views.xml update_contract_advantage_view_form | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
