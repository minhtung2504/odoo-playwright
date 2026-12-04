# Hồ sơ kỹ thuật: `xb.cons.kpi.opening`

Mô tả: KPI Opening Entry  
Loại: model  
Thuộc tính: _description=KPI Opening Entry, _order=company_id, project_id, year desc, month desc, _check_company_auto=True

## Số liệu

- Trường: 19 (Xboss 19, chuẩn bị sửa 0)
- Hàm: 12 (ghi đè hàm chuẩn 0, ghi đè không gọi super 1)
- Nút: 3 (Xboss 3); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 1, 'Trung bình': 4, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_cons_kpi_data | Tùy chỉnh Xboss | define | models/kpi_opening.py:8 |
| hotfix_xb_website_cons_kpi_dashboard_04 | Tùy chỉnh Xboss | extend | models/kpi_opening.py:4 |
| hotfix_xb_website_cons_kpi_dashboard_06 | Tùy chỉnh Xboss | extend | models/kpi_opening.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `company_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company | - | res.company | xb_cons_kpi_data:14 | - |
| Project | `project_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | project.project | xb_cons_kpi_data:15 | - |
| Year | `year` | Integer | Tùy chỉnh Xboss | True | - | - | - | - | xb_cons_kpi_data:16 | - |
| Month | `month` | Integer | Tùy chỉnh Xboss | True | - | - | - | - | xb_cons_kpi_data:17 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `company_id.currency_id` | - | xb_cons_kpi_data:19 | - |
| Opening Plan Revenue | `opening_plan_revenue` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_cons_kpi_data:20 | - |
| Opening Actual Revenue | `opening_actual_revenue` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_cons_kpi_data:21 | - |
| Opening Plan Production | `opening_plan_deliverable` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_cons_kpi_data:22 | - |
| Opening Actual Production | `opening_actual_deliverable` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_cons_kpi_data:23 | - |
| Opening Plan Cash In | `opening_plan_cash_in` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_cons_kpi_data:24 | - |
| Opening Actual Cash In | `opening_actual_cash_in` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_cons_kpi_data:25 | - |
| Opening Plan Cash Out | `opening_plan_cash_out` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_cons_kpi_data:26 | - |
| Opening Actual Cash Out | `opening_actual_cash_out` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_cons_kpi_data:27 | - |
| Reason | `note` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_cons_kpi_data:28 | - |
| State | `state` | Selection | Tùy chỉnh Xboss | True | - | draft | - | `draft` = Draft; `confirmed` = Confirmed | xb_cons_kpi_data:29 | - |
| Responsible Management | `responsible_management_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `project_id.responsible_management_id` | - | xb_cons_kpi_data:31 | - |
| Project Manager | `project_manager_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `project_id.user_id` | - | xb_cons_kpi_data:33 | - |
| Opening Actual Cost | `opening_actual_cost` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | hotfix_xb_website_cons_kpi_dashboard_04:7 | hotfix_xb_website_cons_kpi_dashboard_06 |
| Opening Plan Cost | `opening_plan_cost` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | hotfix_xb_website_cons_kpi_dashboard_06:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | field_default | lambda self: self.env.company | xb_cons_kpi_data |
| `currency_id` | related | company_id.currency_id | - |
| `project_manager_id` | related | project_id.user_id | - |
| `responsible_management_id` | related | project_id.responsible_management_id | - |
| `state` | field_default | draft | xb_cons_kpi_data |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_future_month` | year, month | - | xb_cons_kpi_data/models/kpi_opening.py:85 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_unlink_except_confirmed` | - | Confirmed opening entries cannot be deleted. Set them back to draft first. | xb_cons_kpi_data/models/kpi_opening.py:64 |
| `_check_not_future_month` | year, month | The opening month %(month)s/%(year)s is in the future. Select %(cur_month)s/%(cur_year)s or an earlier month. | xb_cons_kpi_data/models/kpi_opening.py:96 |
| SQL `unique_opening` | UNIQUE(company_id, project_id, year, month) | Opening entry already exists for this project/year/month | xb_cons_kpi_data/models/kpi_opening.py:8 |
| SQL `check_month` | CHECK(month >= 1 AND month <= 12) | The month of an opening entry must be between 1 and 12. | xb_cons_kpi_data/models/kpi_opening.py:8 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm | `action_confirm` | object | - | project.group_project_manager,xb_cons_kpi_data.group_kpi_board_manager | - | xb_cons_kpi_data |
| Confirm | `action_confirm` | object | state != 'draft' | project.group_project_manager,xb_cons_kpi_data.group_kpi_board_manager | - | xb_cons_kpi_data |
| Set to Draft | `action_set_to_draft` | object | state != 'confirmed' | project.group_project_manager,xb_cons_kpi_data.group_kpi_board_manager | - | xb_cons_kpi_data |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_latest_before_period`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_cons_kpi_data | Tùy chỉnh Xboss | models/kpi_opening.py:106 | Không | - | - | - | - | 1 | - | - |
| 2 | hotfix_xb_website_cons_kpi_dashboard_06 | Tùy chỉnh Xboss | models/kpi_opening.py:28 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _confirmed_before_period |

### `_check_not_future_month`
Decorator: `api.constrains('year', 'month')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_cons_kpi_data | Tùy chỉnh Xboss | models/kpi_opening.py:96 | Không | - | - | - | - | - | The opening month %(month)s/%(year)s is in the future. Select %(cur_month)s/%(cur_year)s or an earlier month. | - |

### `_check_state_access`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_cons_kpi_data | Tùy chỉnh Xboss | models/kpi_opening.py:44 | Không | - | - | - | - | - | Only Project Managers and KPI Board Managers can confirm opening entries or set them back to draft. | - |

### `_confirmed_before_period`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_xb_website_cons_kpi_dashboard_06 | Tùy chỉnh Xboss | models/kpi_opening.py:15 | Không | - | - | - | - | 1 | - | - |

### `_is_future_month`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_cons_kpi_data | Tùy chỉnh Xboss | models/kpi_opening.py:78 | Không | - | - | - | - | - | - | - |

### `_older_before_period`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_xb_website_cons_kpi_dashboard_06 | Tùy chỉnh Xboss | models/kpi_opening.py:37 | Không | - | - | - | - | - | - | gọi _confirmed_before_period |

### `_onchange_future_month`
Decorator: `api.onchange('year', 'month')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_cons_kpi_data | Tùy chỉnh Xboss | models/kpi_opening.py:85 | Không | - | - | - | - | - | - | gọi _is_future_month |

### `_unlink_except_confirmed`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_cons_kpi_data | Tùy chỉnh Xboss | models/kpi_opening.py:64 | Không | - | - | - | - | - | Confirmed opening entries cannot be deleted. Set them back to draft first. | - |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_cons_kpi_data | Tùy chỉnh Xboss | models/kpi_opening.py:68 | Không | - | state | - | - | 1 | - | gọi _check_state_access |

### `action_set_to_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_cons_kpi_data | Tùy chỉnh Xboss | models/kpi_opening.py:74 | Không | - | state | - | - | 1 | - | gọi _check_state_access |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_cons_kpi_data | Tùy chỉnh Xboss | models/kpi_opening.py:50 | Có | 1/0 | - | tạo ? | - | - | - | gọi _check_state_access |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_cons_kpi_data | Tùy chỉnh Xboss | models/kpi_opening.py:55 | Có | 2/0 | - | - | - | - | Confirmed opening entries cannot be modified. Set them back to draft first. | gọi _check_state_access |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_kpi_opening | KPI Opening Entries | tree,form | - | - | xb_cons_kpi_data |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_kpi_opening | Opening Entries | menu_kpi_board_root | group_kpi_board_user | xb_cons_kpi_data |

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
| rule_kpi_opening_company | KPI Opening: Multi-Company | [('company_id', 'in', company_ids)] | - | - | xb_cons_kpi_data |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `group_kpi_board_user` | R--- | xb_cons_kpi_data |
| `group_kpi_board_manager` | RWCD | xb_cons_kpi_data |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_cons_kpi_data.group_kpi_board_user` | KPI Board / User | base.group_user |
| `xb_cons_kpi_data.group_kpi_board_manager` | KPI Board / Manager | group_kpi_board_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_06/models/kpi_opening.py:28 _latest_before_period | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| sudo | Trung bình | xb_cons_kpi_data/models/kpi_opening.py:68 action_confirm | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_cons_kpi_data/models/kpi_opening.py:74 action_set_to_draft | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_cons_kpi_data/models/kpi_opening.py:106 _latest_before_period | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_xb_website_cons_kpi_dashboard_06/models/kpi_opening.py:15 _confirmed_before_period | Chạy quyền hệ thống (1 chỗ) |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Set to Draft

- Điểm vào: Set to Draft (hàm action_set_to_draft)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_cons_kpi_data (models/kpi_opening.py:74), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _check_state_access
- Chạy quyền hệ thống (sudo) ở: xb_cons_kpi_data:74
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Confirm

- Điểm vào: Confirm (hàm action_confirm)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_cons_kpi_data (models/kpi_opening.py:68), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _check_state_access
- Chạy quyền hệ thống (sudo) ở: xb_cons_kpi_data:68
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Lưu thay đổi

- Điểm vào: Lưu thay đổi (hàm write)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_cons_kpi_data (models/kpi_opening.py:55), Tùy chỉnh Xboss, gọi super
- Báo lỗi: Confirmed opening entries cannot be modified. Set them back to draft first.
- Hàm phụ được gọi: _check_state_access
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_cons_kpi_data (models/kpi_opening.py:50), Tùy chỉnh Xboss, gọi super
- Hàm phụ được gọi: _check_state_access
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
