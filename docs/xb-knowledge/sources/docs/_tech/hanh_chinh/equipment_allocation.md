# Hồ sơ kỹ thuật: `equipment.allocation`

Mô tả: Allocation Requests  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Allocation Requests, _order=scheduled_date desc, _check_company_auto=True

## Số liệu

- Trường: 18 (Xboss 18, chuẩn bị sửa 0)
- Hàm: 11 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 6 (Xboss 6); báo cáo 0; cron 0; record rule 3
- Phát hiện: {'Cao': 0, 'Trung bình': 2, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_equipment_allocation | Tùy chỉnh Xboss | define | models/equipment_allocation.py:7 |
| xb_equipment_allocation_approval | Tùy chỉnh Xboss | extend | models/equipment_allocation.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Subject | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_equipment_allocation:20 | - |
| Allocation Type | `allocation_type` | Selection | Tùy chỉnh Xboss | True | - | on-demand | - | `on-demand` = On-demand; `permanent` = Permanent | xb_equipment_allocation:21 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company | - | res.company | xb_equipment_allocation:28 | - |
| Equipment Category | `equipment_category_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | maintenance.equipment.category | xb_equipment_allocation:29 | - |
| Equipment | `equipment_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | maintenance.equipment | xb_equipment_allocation:35 | - |
| Scheduled Date | `scheduled_date` | Date | Tùy chỉnh Xboss | True | - | fields.Date.context_today | - | - | xb_equipment_allocation:41 | - |
| - | `request_status` | Selection | Tùy chỉnh Xboss | - | True | new | - | `new` = To Submit; `confirm` = Submitted; `approved` = Approved; `allocated` = Allocated; `returned` = Returned; `cancelled` = Cancelled | xb_equipment_allocation:46 | - |
| Allocate To | `allocate_to` | Selection | Tùy chỉnh Xboss | True | - | employee | - | `employee` = Employee; `department` = Department | xb_equipment_allocation:59 | - |
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_equipment_assign` (lưu) | hr.employee | xb_equipment_allocation:64 | - |
| Department | `department_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_equipment_assign` (lưu) | hr.department | xb_equipment_allocation:66 | - |
| Request Owner | `request_owner_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.uid | - | res.users | xb_equipment_allocation:69 | - |
| Approved By | `approved_by_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.users | xb_equipment_allocation:76 | - |
| Description | `description` | Html | Tùy chỉnh Xboss | - | - | - | - | - | xb_equipment_allocation:83 | - |
| Return Date | `close_date` | Datetime | Tùy chỉnh Xboss | - | True | - | - | - | xb_equipment_allocation:84 | - |
| Return To | `return_to_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.users | xb_equipment_allocation:89 | - |
| Cancelled By | `rejected_by` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.users | xb_equipment_allocation:96 | - |
| Close Reason | `reason` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_equipment_allocation:103 | - |
| Approval Request | `approval_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | approval.request | xb_equipment_allocation_approval:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `allocate_to` | field_default | employee | xb_equipment_allocation |
| `allocation_type` | field_default | on-demand | xb_equipment_allocation |
| `company_id` | field_default | lambda self: self.env.company | xb_equipment_allocation |
| `department_id` | compute | ['allocate_to'] | xb_equipment_allocation |
| `employee_id` | compute | ['allocate_to'] | xb_equipment_allocation |
| `equipment_id` | action_context | active_id | xb_equipment_allocation hr_equipment_allocation_request_action_from_equipment |
| `request_owner_id` | field_default | lambda self: self.env.uid | xb_equipment_allocation |
| `request_status` | field_default | new | xb_equipment_allocation |
| `scheduled_date` | field_default | fields.Date.context_today | xb_equipment_allocation |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `employee_id` | `_compute_equipment_assign` | Có | allocate_to | xb_equipment_allocation/models/equipment_allocation.py:116 |
| `department_id` | `_compute_equipment_assign` | Có | allocate_to | xb_equipment_allocation/models/equipment_allocation.py:116 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_equipment_status` | request_status, equipment_id | Equipment %s is already allocated. | xb_equipment_allocation/models/equipment_allocation.py:106 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm | `action_confirm` | object | request_status != 'new' | - | - | xb_equipment_allocation |
| Approve | `action_approve` | object | request_status != 'confirm' | maintenance.group_equipment_manager | - | xb_equipment_allocation |
| Allocate | `action_allocate` | object | request_status != 'approved' | maintenance.group_equipment_manager | - | xb_equipment_allocation |
| Return | `action_return` | object | request_status != 'allocated' | maintenance.group_equipment_manager | - | xb_equipment_allocation |
| Cancel | `action_cancel` | object | request_status not in ('confirm', 'approved') | - | - | xb_equipment_allocation |
| Set To New | `action_set_to_new` | object | request_status != 'cancelled' | - | - | xb_equipment_allocation |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_action_user_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_equipment_allocation | Tùy chỉnh Xboss | models/equipment_allocation.py:135 | Không | - | reason, rejected_by, request_status | - | - | - | - | - |

### `_check_equipment_status`
Decorator: `api.constrains('request_status', 'equipment_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_equipment_allocation | Tùy chỉnh Xboss | models/equipment_allocation.py:106 | Không | - | - | - | - | - | Equipment %s is already allocated. | - |

### `_compute_equipment_assign`
Decorator: `api.depends('allocate_to')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_equipment_allocation | Tùy chỉnh Xboss | models/equipment_allocation.py:116 | Không | - | department_id, employee_id | - | - | - | - | - |

### `_read_group_request_status`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_equipment_allocation | Tùy chỉnh Xboss | models/equipment_allocation.py:16 | Không | - | - | - | - | - | - | - |

### `action_allocate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_equipment_allocation | Tùy chỉnh Xboss | models/equipment_allocation.py:162 | Không | - | request_status, assign_date, department_id, employee_id, equipment_assign_to | - | - | - | This equipment is not available. If it already allocated somewhere else, please check the equipment allocation history and return the equipment first. | - |

### `action_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_equipment_allocation | Tùy chỉnh Xboss | models/equipment_allocation.py:129 | Không | - | approved_by_id, request_status | - | - | - | Please select an equipment first. | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_equipment_allocation | Tùy chỉnh Xboss | models/equipment_allocation.py:141 | Không | - | - | - | - | - | - | mở equipment.allocation.cancel |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_equipment_allocation | Tùy chỉnh Xboss | models/equipment_allocation.py:126 | Không | - | request_status | - | - | - | - | - |

### `action_return`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_equipment_allocation | Tùy chỉnh Xboss | models/equipment_allocation.py:173 | Không | - | request_status, close_date, return_to_id | - | - | - | - | - |

### `action_set_to_new`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_equipment_allocation | Tùy chỉnh Xboss | models/equipment_allocation.py:156 | Không | - | approved_by_id, close_date, request_status, return_to_id | - | - | - | - | - |

### `create_missing_equipment_allocation_history`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_equipment_allocation | Tùy chỉnh Xboss | models/equipment_allocation.py:181 | Không | - | allocate_to, department_id, employee_id | tạo ? | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_allocation_requests | Allocation Requests | tree,kanban,form | - | {             'search_default_filter_active_requests': 1,         } | xb_equipment_allocation |
| hr_equipment_allocation_request_action_from_equipment | Allocation Requests | tree,kanban,form | [('equipment_id', '=', active_id)] | {             'default_equipment_id': active_id,         } | xb_equipment_allocation |
| create_equipment_allocation_action | Create Equipment Allocation Request | form | - | - | xb_equipment_allocation_approval |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| add_menu_allocation_requests | Allocation Requests | menu_equipment | maintenance.group_equipment_manager,base.group_user | xb_equipment_allocation |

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
| equipment_allocation_owner_rule | Equipment Allocation Request: request owner rule | [('request_owner_id','=', user.id)] | ['base.group_user'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | xb_equipment_allocation |
| equipment_allocation_write_request_owner_rule | Equipment Allocation Request: Request Owner create/edit To Submit | [('request_owner_id','=', user.id), ('request_status', '=', 'new')] | ['base.group_user'] | {'read': '0', 'write': '1', 'create': '1', 'unlink': '0'} | xb_equipment_allocation |
| equipment_allocation_manager | Equipment Allocation: manager | [(1, '=', 1)] | ['maintenance.group_equipment_manager'] | {'read': '1', 'write': '1', 'create': '1', 'unlink': '1'} | xb_equipment_allocation |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | RWCD | xb_equipment_allocation |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `maintenance.group_equipment_manager` | Equipment Manager | base.group_user |
| `product.base.group_user` | - | product.group_product_variant |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sensitive_button_no_group | Trung bình | xb_equipment_allocation/views/equipment_allocation_views.xml allocation_requests_view_form | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_equipment_allocation/views/equipment_allocation_views.xml allocation_requests_view_form | Nút Cancel (action_cancel) không giới hạn nhóm trên view |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Set To New

- Điểm vào: Set To New (hàm action_set_to_new)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_equipment_allocation (models/equipment_allocation.py:156), Tùy chỉnh Xboss, không gọi super
- Trường được gán: approved_by_id; close_date; request_status; return_to_id
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Return

- Điểm vào: Return (hàm action_return)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_equipment_allocation (models/equipment_allocation.py:173), Tùy chỉnh Xboss, không gọi super
- Trường được gán: request_status
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Confirm

- Điểm vào: Confirm (hàm action_confirm)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_equipment_allocation (models/equipment_allocation.py:126), Tùy chỉnh Xboss, không gọi super
- Trường được gán: request_status
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Approve

- Điểm vào: Approve (hàm action_approve)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_equipment_allocation (models/equipment_allocation.py:129), Tùy chỉnh Xboss, không gọi super
- Trường được gán: approved_by_id; request_status
- Báo lỗi: Please select an equipment first.
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Allocate

- Điểm vào: Allocate (hàm action_allocate)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_equipment_allocation (models/equipment_allocation.py:162), Tùy chỉnh Xboss, không gọi super
- Trường được gán: request_status
- Báo lỗi: This equipment is not available.
If it already allocated somewhere else, please check the equipment allocation history and return the equipment first.
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Cancel

- Điểm vào: Cancel (hàm action_cancel)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_equipment_allocation (models/equipment_allocation.py:141), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
