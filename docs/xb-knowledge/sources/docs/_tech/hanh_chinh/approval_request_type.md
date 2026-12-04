# Hồ sơ kỹ thuật: `approval.request.type`

Mô tả: Approval Types  
Loại: model  
Kế thừa: `mail.thread`  
Thuộc tính: _description=Approval Types, _order=sequence, id

## Số liệu

- Trường: 58 (Xboss 58, chuẩn bị sửa 0)
- Hàm: 62 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 6 (Xboss 6); báo cáo 0; cron 0; record rule 4
- Phát hiện: {'Cao': 4, 'Trung bình': 12, 'Thấp': 5, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_approvals | Tùy chỉnh Xboss | define | models/approval_request_type.py:26 |
| xb_approvals_configuration | Tùy chỉnh Xboss | extend | models/multi_approval_type.py:21 |
| xb_maintenance_approval | Tùy chỉnh Xboss | extend | models/approval_request_type.py:4 |
| xb_vehicle_booking_approval | Tùy chỉnh Xboss | extend | models/approval_request_type.py:4 |
| xb_equipment_allocation_approval | Tùy chỉnh Xboss | extend | models/approval_request_type.py:4 |
| xb_material_requisition_approval | Tùy chỉnh Xboss | extend | models/approval_request_type.py:4 |
| xb_business_trip_approval | Tùy chỉnh Xboss | extend | models/approval_request_type.py:4 |
| xb_hr_recruitment_approval | Tùy chỉnh Xboss | extend | models/approval_request_type.py:4 |
| xb_hr_timesheet_approval | Tùy chỉnh Xboss | extend | models/approval_request_type.py:4 |
| xb_hr_manual_attendance_planning_approvals | Tùy chỉnh Xboss | extend | models/approval_request_type.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Title | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_approvals:36 | - |
| Category | `category_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | approval.request.type.category | xb_approvals:37 | - |
| Type | `type` | Selection | Tùy chỉnh Xboss | True | - | generic | - | `generic` = Generic | xb_approvals:38 | xb_maintenance_approval, xb_vehicle_booking_approval, xb_equipment_allocation_approval, xb_material_requisition_approval, xb_business_trip_approval, xb_hr_recruitment_approval, xb_hr_timesheet_approva |
| Description | `description` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_approvals:40 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company | - | res.company | xb_approvals:41 | - |
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_approvals:44 | - |
| Sequence | `sequence` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_approvals:45 | - |
| Image | `image` | Binary | Tùy chỉnh Xboss | - | - | _get_default_image | - | - | xb_approvals:46 | - |
| Has Date | `has_date` | Selection | Tùy chỉnh Xboss | True | - | no | - | `CATEGORY_SELECTION` | xb_approvals:47 | - |
| Has Period | `has_period` | Selection | Tùy chỉnh Xboss | True | - | no | - | `CATEGORY_SELECTION` | xb_approvals:48 | - |
| Has Quantity | `has_quantity` | Selection | Tùy chỉnh Xboss | True | - | no | - | `CATEGORY_SELECTION` | xb_approvals:49 | - |
| Has Amount | `has_amount` | Selection | Tùy chỉnh Xboss | True | - | no | - | `CATEGORY_SELECTION` | xb_approvals:50 | - |
| Has Number | `has_number` | Selection | Tùy chỉnh Xboss | True | - | no | - | `CATEGORY_SELECTION` | xb_approvals:51 | - |
| Has Count | `has_count` | Selection | Tùy chỉnh Xboss | True | - | no | - | `CATEGORY_SELECTION` | xb_approvals:52 | - |
| Has Reference | `has_reference` | Selection | Tùy chỉnh Xboss | True | - | no | - | `CATEGORY_SELECTION` | xb_approvals:53 | - |
| Has Contact | `has_partner` | Selection | Tùy chỉnh Xboss | True | - | no | - | `CATEGORY_SELECTION` | xb_approvals:56 | - |
| Has Payment | `has_payment_method` | Selection | Tùy chỉnh Xboss | True | - | no | - | `CATEGORY_SELECTION` | xb_approvals:57 | - |
| Has Location | `has_location` | Selection | Tùy chỉnh Xboss | True | - | no | - | `CATEGORY_SELECTION` | xb_approvals:58 | - |
| Has To Location | `has_to_location` | Selection | Tùy chỉnh Xboss | True | - | no | - | `CATEGORY_SELECTION` | xb_approvals:59 | - |
| Documents | `requirer_document` | Selection | Tùy chỉnh Xboss | True | - | optional | - | `required` = Required; `optional` = Optional | xb_approvals:60 | - |
| Request Description | `requirer_description` | Selection | Tùy chỉnh Xboss | True | - | optional | - | `required` = Required; `optional` = Optional | xb_approvals:61 | - |
| Has Product | `has_product` | Selection | Tùy chỉnh Xboss | True | - | no | - | `CATEGORY_SELECTION` | xb_approvals:62 | - |
| Manager Approval | `manager_approval` | Selection | Tùy chỉnh Xboss | True | - | required | - | `CATEGORY_SELECTION` | xb_approvals:65 | - |
| Department Manager Approval | `department_manager_approval` | Selection | Tùy chỉnh Xboss | True | - | no | - | `CATEGORY_SELECTION` | xb_approvals:76 | - |
| Chief Officer Approval | `chief_officer_approval` | Selection | Tùy chỉnh Xboss | True | - | no | - | `CATEGORY_SELECTION` | xb_approvals:77 | - |
| Type Approvers | `approver_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | approval.request.type.approver | xb_approvals:78 | - |
| Minimum Approvals | `minimum_approvals` | Integer | Tùy chỉnh Xboss | True | - | 1 | - | - | xb_approvals:83 | - |
| Minimum Approvals Exceed Warning | `minimum_approvals_exceed_warning` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_minimum_approvals_exceed_warning` | - | xb_approvals:92 | - |
| Sequential Approvals | `sequential_approvals` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_approvals:96 | - |
| Code | `sequence_code` | Char | Tùy chỉnh Xboss | False | - | - | - | - | xb_approvals:99 | - |
| Reference Sequence | `sequence_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | ir.sequence | xb_approvals:100 | - |
| Approval Request | `request_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | approval.request | xb_approvals:104 | - |
| Number of requests to validate | `request_to_validate_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_user_requests_count` | - | xb_approvals:105 | - |
| Number of requests validated | `request_validated_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_user_requests_count` | - | xb_approvals:106 | - |
| Requests Count | `requests_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_requests_count` | - | xb_approvals:107 | - |
| Waiting Approval Requests | `waiting_requests_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_requests_count` | - | xb_approvals:108 | - |
| Approved Requests | `approved_requests_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_requests_count` | - | xb_approvals:109 | - |
| Days to Approve | `days_to_approve` | Integer | Tùy chỉnh Xboss | True | - | 1 | - | - | xb_approvals:110 | - |
| Apply for Model? | `apply_for_model` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_approvals_configuration:25 | - |
| Configured? | `is_configured` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_approvals_configuration:26 | - |
| Approved Action | `approve_python_code` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_approvals_configuration:27 | - |
| Refused Action | `refuse_python_code` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_approvals_configuration:28 | - |
| Pending Action | `pending_python_code` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_approvals_configuration:29 | - |
| Cancel Action | `cancel_python_code` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_approvals_configuration:30 | - |
| - | `domain` | Text | Tùy chỉnh Xboss | - | - | [] | - | - | xb_approvals_configuration:32 | - |
| Model | `model_id` | Selection | Tùy chỉnh Xboss | - | - | - | - | `_list_all_models` | xb_approvals_configuration:33 | - |
| Free Create? | `is_free_create` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_approvals_configuration:34 | - |
| Hide Buttons from Model View? | `hide_button` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_approvals_configuration:35 | - |
| State / Stage Field | `state_field_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | ir.model.fields | xb_approvals_configuration:36 | - |
| Constraint Fields | `constraint_field_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | ir.model.fields | xb_approvals_configuration:37 | - |
| - | `constraint_field_names` | Serialized | Tùy chỉnh Xboss | - | - | - | compute `_compute_constraint_field_names` (lưu) | - | xb_approvals_configuration:40 | - |
| Groups | `group_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.groups | xb_approvals_configuration:44 | - |
| - | `is_global` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_global` (lưu) | - | xb_approvals_configuration:47 | - |
| - | `next_move_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | approval.request.type | xb_approvals_configuration:49 | - |
| - | `next_move_policy` | Selection | Tùy chỉnh Xboss | - | - | auto | - | `auto` = Automatically; `manu` = Manually | xb_approvals_configuration:52 | - |
| Show Request After Create? | `display_request_post_creation` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_approvals_configuration:55 | - |
| - | `request_tmpl` | Html | Tùy chỉnh Xboss | - | - | _get_default_description | - | - | xb_approvals_configuration:79 | - |
| Has Business Trip Expense | `has_business_trip_expense` | Selection | Tùy chỉnh Xboss | True | - | no | - | `CATEGORY_SELECTION` | xb_business_trip_approval:8 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_approvals |
| `approved_requests_count` | compute | - | xb_approvals |
| `chief_officer_approval` | field_default | no | xb_approvals |
| `company_id` | field_default | lambda self: self.env.company | xb_approvals |
| `constraint_field_names` | compute | ['state_field_id', 'constraint_field_ids'] | xb_approvals_configuration |
| `days_to_approve` | field_default | 1 | xb_approvals |
| `department_manager_approval` | field_default | no | xb_approvals |
| `display_request_post_creation` | field_default | True | xb_approvals_configuration |
| `domain` | field_default | [] | xb_approvals_configuration |
| `has_amount` | field_default | no | xb_approvals |
| `has_amount` | onchange | ['apply_for_model'] | xb_approvals_configuration _reset_values |
| `has_business_trip_expense` | field_default | no | xb_business_trip_approval |
| `has_count` | field_default | no | xb_approvals |
| `has_count` | onchange | ['apply_for_model'] | xb_approvals_configuration _reset_values |
| `has_date` | field_default | no | xb_approvals |
| `has_date` | onchange | ['apply_for_model'] | xb_approvals_configuration _reset_values |
| `has_location` | field_default | no | xb_approvals |
| `has_location` | onchange | ['apply_for_model'] | xb_approvals_configuration _reset_values |
| `has_number` | field_default | no | xb_approvals |
| `has_number` | onchange | ['apply_for_model'] | xb_approvals_configuration _reset_values |
| `has_partner` | field_default | no | xb_approvals |
| `has_partner` | onchange | ['apply_for_model'] | xb_approvals_configuration _reset_values |
| `has_payment_method` | field_default | no | xb_approvals |
| `has_payment_method` | onchange | ['apply_for_model'] | xb_approvals_configuration _reset_values |
| `has_period` | field_default | no | xb_approvals |
| `has_period` | onchange | ['apply_for_model'] | xb_approvals_configuration _reset_values |
| `has_product` | field_default | no | xb_approvals |
| `has_product` | onchange | ['apply_for_model'] | xb_approvals_configuration _reset_values |
| `has_product` | onchange | ['type'] | xb_material_requisition_approval _onchange_type_material_requisition |
| `has_quantity` | field_default | no | xb_approvals |
| `has_quantity` | onchange | ['apply_for_model'] | xb_approvals_configuration _reset_values |
| `has_quantity` | onchange | ['type'] | xb_material_requisition_approval _onchange_type_material_requisition |
| `has_reference` | field_default | no | xb_approvals |
| `has_reference` | onchange | ['apply_for_model'] | xb_approvals_configuration _reset_values |
| `has_to_location` | field_default | no | xb_approvals |
| `has_to_location` | onchange | ['apply_for_model'] | xb_approvals_configuration _reset_values |
| `image` | field_default | _get_default_image | xb_approvals |
| `is_global` | compute | ['group_ids'] | xb_approvals_configuration |
| `manager_approval` | field_default | required | xb_approvals |
| `minimum_approvals` | field_default | 1 | xb_approvals |
| `minimum_approvals_exceed_warning` | compute | ['lang', 'minimum_approvals', 'approver_ids', 'manager_approval', 'department_manager_approval', 'chief_officer_approval'] | xb_approvals |
| `next_move_policy` | field_default | auto | xb_approvals_configuration |
| `request_tmpl` | field_default | _get_default_description | xb_approvals_configuration |
| `request_to_validate_count` | compute | - | xb_approvals |
| `request_validated_count` | compute | - | xb_approvals |
| `requests_count` | compute | - | xb_approvals |
| `requirer_description` | field_default | optional | xb_approvals |
| `requirer_description` | onchange | ['apply_for_model'] | xb_approvals_configuration _reset_values |
| `requirer_description` | onchange | ['type'] | xb_maintenance_approval _onchange_type_maintenance |
| `requirer_description` | onchange | ['type'] | xb_equipment_allocation_approval _onchange_type_equipment_allocation |
| `requirer_document` | field_default | optional | xb_approvals |
| `requirer_document` | onchange | ['apply_for_model'] | xb_approvals_configuration _reset_values |
| `sequence_id` | create_override | - | xb_approvals |
| `sequential_approvals` | field_default | - | xb_approvals |
| `type` | field_default | generic | xb_hr_manual_attendance_planning_approvals |
| `waiting_requests_count` | compute | - | xb_approvals |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_reset_values` | apply_for_model | has_amount, has_count, has_date, has_location, has_number, has_partner, has_payment_method, has_period, has_product, has_quantity, has_reference, has_to_location, requirer_description, requirer_docume | xb_approvals_configuration/models/multi_approval_type.py:208 |
| `_onchange_type_maintenance` | type | requirer_description | xb_maintenance_approval/models/approval_request_type.py:10 |
| `_onchange_type_equipment_allocation` | type | requirer_description | xb_equipment_allocation_approval/models/approval_request_type.py:11 |
| `_onchange_type_material_requisition` | type | has_product, has_quantity | xb_material_requisition_approval/models/approval_request_type.py:10 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `minimum_approvals_exceed_warning` | `_compute_minimum_approvals_exceed_warning` | Không | lang, minimum_approvals, approver_ids, manager_approval, department_manager_approval, chief_officer_approval | xb_approvals/models/approval_request_type.py:155 |
| `request_to_validate_count` | `_compute_user_requests_count` | Không | - | xb_approvals/models/approval_request_type.py:123 |
| `request_validated_count` | `_compute_user_requests_count` | Không | - | xb_approvals/models/approval_request_type.py:123 |
| `requests_count` | `_compute_requests_count` | Không | - | xb_approvals/models/approval_request_type.py:134 |
| `waiting_requests_count` | `_compute_requests_count` | Không | - | xb_approvals/models/approval_request_type.py:134 |
| `approved_requests_count` | `_compute_requests_count` | Không | - | xb_approvals/models/approval_request_type.py:134 |
| `constraint_field_names` | `_compute_constraint_field_names` | Có | state_field_id, constraint_field_ids | xb_approvals_configuration/models/multi_approval_type.py:58 |
| `is_global` | `_compute_global` | Có | group_ids | xb_approvals_configuration/models/multi_approval_type.py:101 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_approver_ids` | approver_ids | An user may not be in the approver list multiple times. | xb_approvals/models/approval_request_type.py:167 |
| `_check_minimum_approvals` | minimum_approvals, approver_ids, manager_approval, department_manager_approval, chief_officer_approval | Minimum Approval must be equal or superior to the sum of required Approvers. | xb_approvals/models/approval_request_type.py:173 |
| `_check_sequential_approvals` | sequential_approvals | Sequential approvals is not allowed for the request type that has optional manager approval.; Sequential approvals is not allowed for the request type that has optional department manager approval.; Sequential approvals is not allowed for the request type that has optional chief officer approval.; Sequential approvals is not allowed for the request type that has optional approvers. | xb_approvals/models/approval_request_type.py:183 |
| `_check_python_code` | approve_python_code, refuse_python_code | -; -; Invalid python syntax; Invalid python syntax | xb_approvals_configuration/models/multi_approval_type.py:82 |
| SQL `minimum_approvals_check` | CHECK (minimum_approvals > 0) | Minimum approvals must be greater than zero | xb_approvals/models/approval_request_type.py:26 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `create_request` | object | - | - | - | xb_approvals |
| Configure | `action_configure` | object | not active or is_configured or not apply_for_model | - | - | xb_approvals_configuration |
| Configure | `action_configure` | object | not active or not apply_for_model | - | - | xb_approvals_configuration |
| Configure | `action_configure` | object | - | - | - | xb_approvals_configuration |
| - | `create_request` | - | - | - | - | xb_approvals_configuration |
| - | `create_request` | - | - | - | - | xb_approvals_configuration |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request_type.py:237 | Có | 1/0 | sequence_id | tạo ?; tạo ir.sequence | - | 1 | - | - |
| 2 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:197 | Có | 0/2 | - | tạo ? | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request_type.py:249 | Có | 2/0 | sequence_id | tạo ir.sequence | - | 3 | - | - |
| 2 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:202 | Có | 0/2 | - | - | - | - | - | - |

### `_check_approver_ids`
Decorator: `api.constrains('approver_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request_type.py:167 | Không | - | - | - | - | - | An user may not be in the approver list multiple times. | - |

### `_check_minimum_approvals`
Decorator: `api.constrains('minimum_approvals', 'approver_ids', 'manager_approval', 'department_manager_approval', 'chief_officer_approval')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request_type.py:173 | Không | - | - | - | - | - | Minimum Approval must be equal or superior to the sum of required Approvers. | - |

### `_check_python_code`
Decorator: `api.constrains('approve_python_code', 'refuse_python_code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:82 | Không | - | - | - | - | 2 | -; -; Invalid python syntax; Invalid python syntax | - |

### `_check_sequential_approvals`
Decorator: `api.constrains('sequential_approvals')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request_type.py:183 | Không | - | - | - | - | - | Sequential approvals is not allowed for the request type that has optional manager approval.; Sequential approvals is not allowed for the request type that has optional department manager approval.; S | - |

### `_compute_constraint_field_names`
Decorator: `api.depends('state_field_id', 'constraint_field_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:58 | Không | - | constraint_field_names | - | - | - | - | - |

### `_compute_domain`
Decorator: `api.model`, `tools.conditional('xml' not in config['dev_mode'], tools.ormcache('self.env.uid', 'self.env.user.company_id.id', 'self.env.su', 'model_name', 'tuple(self._compute_domain_context_values())'))`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:168 | Không | - | - | - | - | 1 | - | gọi _get_types |

### `_compute_domain_context_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:150 | Không | - | - | - | - | - | - | gọi _compute_domain_keys |

### `_compute_domain_keys`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:144 | Không | - | - | - | - | - | - | - |

### `_compute_global`
Decorator: `api.depends('group_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:101 | Không | - | is_global | - | - | - | - | - |

### `_compute_minimum_approvals_exceed_warning`
Decorator: `api.depends_context('lang')`, `api.depends('minimum_approvals', 'approver_ids', 'manager_approval', 'department_manager_approval', 'chief_officer_approval')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request_type.py:155 | Không | - | minimum_approvals_exceed_warning | - | - | - | - | - |

### `_compute_requests_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request_type.py:134 | Không | - | approved_requests_count, requests_count, waiting_requests_count | - | - | - | - | - |

### `_compute_user_requests_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request_type.py:123 | Không | - | request_to_validate_count, request_validated_count | - | - | - | - | - |

### `_count_required_appovers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request_type.py:194 | Không | - | - | - | - | - | - | - |

### `_create_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:360 | Không | - | - | tạo ?; tạo ir.model.data | - | - | Not found the action ! | ref xb_approvals_configuration.request_approval_action,xb_approvals_configuration.action_open_request,xb_approvals_configuration.rework_approval_action; gọi _get_view_name |

### `_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:286 | Không | - | - | - | - | - | - | - |

### `_fetch_types`
Decorator: `api.model`, `tools.conditional('xml' not in config['dev_mode'], tools.ormcache('self.env.uid', 'self.env.user.company_id.id', 'self.env.su', 'model_name'))`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:118 | Không | - | - | - | 1 | - | - | - |

### `_get_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request_type.py:200 | Không | - | default_approval_type_id, default_company_id, search_default_approval_type_id | - | - | - | - | - |

### `_get_applied_models`
Decorator: `api.model`, `tools.ormcache()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:742 | Không | - | - | - | - | - | - | - |

### `_get_approvers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request_type.py:273 | Không | - | - | - | - | - | - | - |

### `_get_deadline`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request_type.py:269 | Không | - | - | - | - | - | - | - |

### `_get_default_description`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:66 | Không | - | - | - | - | - | - | - |

### `_get_default_image`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request_type.py:32 | Không | - | - | - | - | - | - | - |

### `_get_eval_context`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:637 | Không | - | run_python_code | - | 1 | - | Something is wrong ! | - |

### `_get_type_potential`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:810 | Không | - | - | - | - | - | - | - |

### `_get_types`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:106 | Không | - | - | - | - | - | - | gọi _fetch_types |

### `_get_view_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:493 | Không | - | - | - | - | - | - | - |

### `_get_view_xmlid`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:489 | Không | - | - | - | - | - | - | gọi _get_view_name |

### `_list_all_models`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:256 | Không | - | - | - | 1 | - | - | - |

### `_make_err_msg`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:778 | Không | - | - | - | - | - | - | - |

### `_onchange_type_equipment_allocation`
Decorator: `api.onchange('type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_equipment_allocation_approval | Tùy chỉnh Xboss | models/approval_request_type.py:11 | Không | - | requirer_description | - | - | - | - | - |

### `_onchange_type_maintenance`
Decorator: `api.onchange('type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_maintenance_approval | Tùy chỉnh Xboss | models/approval_request_type.py:10 | Không | - | requirer_description | - | - | - | - | - |

### `_onchange_type_material_requisition`
Decorator: `api.onchange('type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_material_requisition_approval | Tùy chỉnh Xboss | models/approval_request_type.py:10 | Không | - | has_product, has_quantity | - | - | - | - | - |

### `_reset_values`
Decorator: `api.onchange('apply_for_model')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:208 | Không | - | has_amount, has_count, has_date, has_location, has_number, has_partner, has_payment_method, has_period, has_product, has_quantity, has_reference, has_to_location, requirer_description, requirer_docume | - | - | - | - | - |

### `_run`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:695 | Không | - | - | - | - | - | - | gọi _get_eval_context,exec_func |

### `action_archive`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:225 | Có | 0/2 | - | - | - | 1 | - | gọi unlink_views,write |

### `action_configure`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:583 | Không | - | is_configured | - | - | 1 | - | gọi check_state_field,clean_created_fields,create_compute_field,create_fields,create_views |

### `action_view_requests`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request_type.py:213 | Không | - | create | - | - | - | - | - |

### `check_rule`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:749 | Không | - | - | - | - | - | - | gọi _get_applied_models,_get_types,_make_err_msg |

### `check_state_field`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:496 | Không | - | state_field_id | - | - | - | Domain is required ! | ref xb_approvals_configuration.multi_approval_type_view_form_popup; mở approval.request.type; gọi _domain,write |

### `clean_created_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:539 | Không | - | - | - | 2 | 1 | - | - |

### `compute_need_approval`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:616 | Không | - | - | - | - | 1 | - | gọi domain_get |

### `create_compute_field`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:312 | Không | - | compute | tạo ? | - | - | - | gọi get_compute_val |

### `create_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:291 | Không | - | - | tạo ? | - | - | - | - |

### `create_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request_type.py:225 | Không | - | - | - | - | - | - | mở approval.request |

### `create_views`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:350 | Không | - | - | - | - | - | This model has no form view ! | gọi _create_view,get_extended_view,get_primary_views |

### `domain_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:185 | Không | - | - | - | - | - | - | gọi _compute_domain |

### `exec_func`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:721 | Không | - | - | - | - | - | -;  Approval Type is not configured properly, contact your administrator for help!  | - |

### `filter_type`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:785 | Không | - | - | - | - | - | - | gọi _get_type_potential |

### `get_action_approve_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:708 | Không | - | - | - | - | - | - | - |

### `get_action_cancel_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:717 | Không | - | - | - | - | - | - | - |

### `get_action_pending_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:714 | Không | - | - | - | - | - | - | - |

### `get_action_refuse_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:711 | Không | - | - | - | - | - | - | - |

### `get_compute_val`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:305 | Không | - | - | - | - | - | - | - |

### `get_extended_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:340 | Không | - | - | - | - | - | - | ref view_name; gọi _get_view_xmlid |

### `get_primary_views`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:331 | Không | - | - | - | - | - | - | - |

### `open_submitted_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:266 | Không | - | context | - | - | - | - | - |

### `run`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:687 | Không | - | - | - | - | - | - | gọi _run |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:191 | Có | 0/2 | - | - | - | - | - | - |

### `unlink_views`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:247 | Không | - | - | - | - | - | - | gọi get_extended_view,get_primary_views |

### `update_x_field`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval_type.py:630 | Không | - | fi | - | - | 1 | Something wrong ! | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| approval_request_type_action | Approval Request Types | tree,form | - | {} | xb_approvals |
| approval_request_type_kanban | Dashboard | kanban,form | - | - | xb_approvals |
| approval_request_type_recruitment_action | Approval Request Types | kanban | [('type','=','recruitment')] | {} | xb_hr_recruitment_approval |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| approval_request_type_menu | New Request | - | - | xb_approvals |
| approval_request_type_menu_configuration | Approval Types | - | group_approval_admin | xb_approvals |
| menu_approval_request_type_recruitment | Approval Request | xb_recruitment_approval_root_menu | - | xb_hr_recruitment_approval |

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
| approval_type_comp_rule | Approval Type Multi-company rule | [('company_id', 'in', company_ids)] | - | - | xb_approvals |
| id_multi_approval_type_on_unlink_rule | Rule on Multi Approval Type: Delete Unconfigued Type Only | [('is_configured','=', False)] | - | {'read': '0', 'write': '0', 'create': '0', 'unlink': '1'} | xb_approvals_configuration |
| approval_request_type_rule_group_user | Timesheet Type Cannot Read | [('type', '!=', 'timesheets')] | ['base.group_user'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | xb_hr_timesheet_approval |
| approval_request_type_rule_group_hr_timesheet_user | See Owner Timesheet - Timesheet Type | [(1, '=', 1)] | ['hr_timesheet.group_hr_timesheet_user'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | xb_hr_timesheet_approval |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | xb_approvals |
| `group_approval_officer` | R--- | xb_approvals |
| `group_approval_admin` | RWCD | xb_approvals |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `xb_approvals.group_approval_officer` | Officer | - |
| `xb_approvals.group_approval_admin` | Administrator | group_approval_officer |
| `hr_recruitment.base.group_user` | - | hr_recruitment.group_applicant_cv_display |
| `project.base.group_user` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `hr_timesheet.group_hr_timesheet_user` | User: own timesheets only | base.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_approvals_configuration/models/multi_approval_type.py:118 _fetch_types | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_approvals_configuration/models/multi_approval_type.py:256 _list_all_models | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_approvals_configuration/models/multi_approval_type.py:539 clean_created_fields | 2 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_approvals_configuration/models/multi_approval_type.py:637 _get_eval_context | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| sudo | Trung bình | xb_approvals/models/approval_request_type.py:237 create | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approvals/models/approval_request_type.py:249 write | Chạy quyền hệ thống (3 chỗ) |
| sudo | Trung bình | xb_approvals_configuration/models/multi_approval_type.py:82 _check_python_code | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_approvals_configuration/models/multi_approval_type.py:168 _compute_domain | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approvals_configuration/models/multi_approval_type.py:225 action_archive | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_approvals_configuration/models/multi_approval_type.py:340 get_extended_view | Tham chiếu cứng: view_name |
| env_ref | Trung bình | xb_approvals_configuration/models/multi_approval_type.py:360 _create_view | Tham chiếu cứng: xb_approvals_configuration.request_approval_action, xb_approvals_configuration.action_open_request, xb_approvals_configuration.rework_approval_action |
| env_ref | Trung bình | xb_approvals_configuration/models/multi_approval_type.py:496 check_state_field | Tham chiếu cứng: xb_approvals_configuration.multi_approval_type_view_form_popup |
| sudo | Trung bình | xb_approvals_configuration/models/multi_approval_type.py:539 clean_created_fields | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approvals_configuration/models/multi_approval_type.py:583 action_configure | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approvals_configuration/models/multi_approval_type.py:616 compute_need_approval | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approvals_configuration/models/multi_approval_type.py:630 update_x_field | Chạy quyền hệ thống (1 chỗ) |
| field_not_on_view | Thấp | xb_approvals/models/approval_request_type.py:100 | Trường sequence_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approvals/models/approval_request_type.py:104 | Trường request_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approvals_configuration/models/multi_approval_type.py:34 | Trường is_free_create không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approvals_configuration/models/multi_approval_type.py:40 | Trường constraint_field_names không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approvals_configuration/models/multi_approval_type.py:47 | Trường is_global không có trên view nào đã quét |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Configure

- Điểm vào: Configure (hàm action_configure)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_approvals_configuration (models/multi_approval_type.py:583), Tùy chỉnh Xboss, không gọi super
- Trường được gán: is_configured
- Hàm phụ được gọi: check_state_field; clean_created_fields; create_compute_field; create_fields; create_views
- Chạy quyền hệ thống (sudo) ở: xb_approvals_configuration:583
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### create_request

- Điểm vào: create_request (hàm create_request)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_approvals (models/approval_request_type.py:225), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_approvals (models/approval_request_type.py:237), Tùy chỉnh Xboss, gọi super
  2. xb_approvals_configuration (models/multi_approval_type.py:197), Tùy chỉnh Xboss, gọi super
- Tạo bản ghi: ir.sequence
- Chạy quyền hệ thống (sudo) ở: xb_approvals:237
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Lưu thay đổi

- Điểm vào: Lưu thay đổi (hàm write)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_approvals (models/approval_request_type.py:249), Tùy chỉnh Xboss, gọi super
  2. xb_approvals_configuration (models/multi_approval_type.py:202), Tùy chỉnh Xboss, gọi super
- Trường được gán: sequence_id
- Tạo bản ghi: ir.sequence
- Chạy quyền hệ thống (sudo) ở: xb_approvals:249
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
