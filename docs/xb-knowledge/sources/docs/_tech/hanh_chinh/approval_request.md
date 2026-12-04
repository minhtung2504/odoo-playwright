# Hồ sơ kỹ thuật: `approval.request`

Mô tả: Approval Request  
Loại: model  
Kế thừa: `mail.thread.main.attachment`, `mail.activity.mixin`  
Thuộc tính: _description=Approval Request, _order=date desc, id desc, _check_company_auto=True

## Số liệu

- Trường: 90 (Xboss 90, chuẩn bị sửa 0)
- Hàm: 100 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 34 (Xboss 34); báo cáo 0; cron 0; record rule 9
- Phát hiện: {'Cao': 0, 'Trung bình': 30, 'Thấp': 16, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_approvals | Tùy chỉnh Xboss | define | models/approval_request.py:6 |
| xb_approvals_configuration | Tùy chỉnh Xboss | extend | models/multi_approval.py:14 |
| xb_maintenance_approval | Tùy chỉnh Xboss | extend | models/approval_request.py:5 |
| xb_vehicle_booking_approval | Tùy chỉnh Xboss | extend | models/approval_request.py:4 |
| cc1_vehicle_booking_approval | Tùy chỉnh Xboss | extend | models/approval_request.py:5 |
| xb_equipment_allocation_approval | Tùy chỉnh Xboss | extend | models/approval_request.py:5 |
| xb_material_requisition_approval | Tùy chỉnh Xboss | extend | models/approval_request.py:5 |
| xb_business_trip_approval | Tùy chỉnh Xboss | extend | models/approval_request.py:5 |
| xb_hr_recruitment_approval | Tùy chỉnh Xboss | extend | models/approval_request.py:5 |
| xb_hr_timesheet_approval | Tùy chỉnh Xboss | extend | models/approval_request.py:5 |
| xb_hr_overtime_timesheet_approval | Tùy chỉnh Xboss | extend | models/approval_request.py:4 |
| xb_hr_manual_attendance_planning_approvals | Tùy chỉnh Xboss | extend | models/approval_request.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Code | `name` | Char | Tùy chỉnh Xboss | - | True | - | - | - | xb_approvals:21 | - |
| Approval Subject | `title` | Char | Tùy chỉnh Xboss | True | - | False | - | - | xb_approvals:22 | cc1_vehicle_booking_approval |
| Approval Type | `approval_type_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | approval.request.type | xb_approvals:23 | - |
| - | `approval_type_image` | Binary | Tùy chỉnh Xboss | - | - | - | related `approval_type_id.image` | - | xb_approvals:27 | - |
| Type | `type` | Selection | Tùy chỉnh Xboss | - | - | - | related `approval_type_id.type` | - | xb_approvals:28 | - |
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.user.employee_id | - | hr.employee | xb_approvals:29 | - |
| Request Owner | `request_owner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `employee_id.user_id` | res.users | xb_approvals:34 | - |
| Department | `department_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_department` (lưu) | hr.department | xb_approvals:36 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `approval_type_id.company_id` | - | xb_approvals:42 | - |
| Deadline | `deadline` | Date | Tùy chỉnh Xboss | True | False | - | compute `_compute_deadline` (lưu) | - | xb_approvals:43 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | - | True | new | compute `_compute_state` (lưu) | `new` = To Submit; `pending` = Submitted; `approved` = Approved; `refused` = Refused; `done` = Done; `cancel` = Cancelled | xb_approvals:47 | - |
| Approved Date | `approved_date` | Datetime | Tùy chỉnh Xboss | - | - | - | compute `_compute_state` (lưu) | - | xb_approvals:56 | - |
| Date Done | `date_done` | Datetime | Tùy chỉnh Xboss | - | True | - | - | - | xb_approvals:57 | - |
| My Approval Status | `my_state` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_my_state` | `new` = New; `pending` = To Approve; `waiting` = Waiting; `approved` = Approved; `refused` = Refused; `cancel` = Cancelled | xb_approvals:58 | - |
| Approval Progress | `progress` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_progress` | - | xb_approvals:66 | - |
| Forcing Approver | `forcing_approver_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.users | xb_approvals:70 | - |
| Forcing Reason | `forcing_reason` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_approvals:73 | - |
| Has Access To Request | `has_access_to_request` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_has_access_to_request` | - | xb_approvals:75 | - |
| Can Change Request Owner | `change_request_owner` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_has_access_to_request` | - | xb_approvals:76 | - |
| Approvers | `user_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_approvers` (lưu) | res.users | xb_approvals:78 | - |
| Last Approver | `last_approver_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_last_approver_id` (lưu) | res.users | xb_approvals:82 | - |
| Next Approver | `next_approver_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_next_approver_id` (lưu) | res.users | xb_approvals:86 | - |
| Refuse Reason | `refuse_reason` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_approvals:91 | - |
| Attachments | `attachment_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | ir.attachment | xb_approvals:94 | - |
| Number of Attachments | `attachment_number` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_attachment_number` | - | xb_approvals:95 | - |
| Description | `description` | Html | Tùy chỉnh Xboss | - | - | - | - | - | xb_approvals:96 | - |
| Date | `date` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | xb_approvals:97 | - |
| Date start | `date_start` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | xb_approvals:98 | - |
| Date end | `date_end` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | xb_approvals:99 | - |
| Quantity | `quantity` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_approvals:100 | - |
| Location | `location` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_approvals:101 | - |
| To Location | `to_location` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_approvals:102 | xb_vehicle_booking_approval |
| Date Confirmed | `date_confirmed` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | xb_approvals:103 | - |
| Contact | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_approvals:104 | - |
| Amount | `amount` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_approvals:105 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_currency_id` (lưu) | res.currency | xb_approvals:106 | - |
| Number | `number` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_approvals:107 | - |
| Count | `count` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_approvals:108 | - |
| Reference | `reference` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_approvals:109 | - |
| Request Approvers | `approver_ids` | One2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_approver_ids` (lưu) | approval.request.approver | xb_approvals:110 | - |
| - | `product_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | approval.product.line | xb_approvals:112 | - |
| - | `has_date` | Selection | Tùy chỉnh Xboss | - | - | - | related `approval_type_id.has_date` | - | xb_approvals:114 | - |
| - | `has_period` | Selection | Tùy chỉnh Xboss | - | - | - | related `approval_type_id.has_period` | - | xb_approvals:115 | - |
| - | `has_quantity` | Selection | Tùy chỉnh Xboss | - | - | - | related `approval_type_id.has_quantity` | - | xb_approvals:116 | - |
| - | `has_amount` | Selection | Tùy chỉnh Xboss | - | - | - | related `approval_type_id.has_amount` | - | xb_approvals:117 | - |
| - | `has_number` | Selection | Tùy chỉnh Xboss | - | - | - | related `approval_type_id.has_number` | - | xb_approvals:118 | - |
| - | `has_count` | Selection | Tùy chỉnh Xboss | - | - | - | related `approval_type_id.has_count` | - | xb_approvals:119 | - |
| - | `has_reference` | Selection | Tùy chỉnh Xboss | - | - | - | related `approval_type_id.has_reference` | - | xb_approvals:120 | - |
| - | `has_partner` | Selection | Tùy chỉnh Xboss | - | - | - | related `approval_type_id.has_partner` | - | xb_approvals:121 | - |
| - | `has_payment_method` | Selection | Tùy chỉnh Xboss | - | - | - | related `approval_type_id.has_payment_method` | - | xb_approvals:122 | - |
| - | `has_location` | Selection | Tùy chỉnh Xboss | - | - | - | related `approval_type_id.has_location` | - | xb_approvals:123 | - |
| - | `has_to_location` | Selection | Tùy chỉnh Xboss | - | - | - | related `approval_type_id.has_to_location` | - | xb_approvals:124 | - |
| - | `has_product` | Selection | Tùy chỉnh Xboss | - | - | - | related `approval_type_id.has_product` | - | xb_approvals:125 | - |
| - | `requirer_document` | Selection | Tùy chỉnh Xboss | - | - | - | related `approval_type_id.requirer_document` | - | xb_approvals:126 | - |
| - | `requirer_description` | Selection | Tùy chỉnh Xboss | - | - | - | related `approval_type_id.requirer_description` | - | xb_approvals:127 | - |
| - | `minimum_approvals` | Integer | Tùy chỉnh Xboss | - | - | - | related `approval_type_id.minimum_approvals` | - | xb_approvals:128 | - |
| - | `sequential_approvals` | Boolean | Tùy chỉnh Xboss | - | - | - | related `approval_type_id.sequential_approvals` | - | xb_approvals:129 | - |
| Origin | `origin_ref` | Reference | Tùy chỉnh Xboss | - | - | - | - | `_selection_target_model` | xb_approvals_configuration:17 | - |
| Maintenance Request | `maintenance_request_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | maintenance.request | xb_maintenance_approval:8 | - |
| Equipment | `equipment_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | maintenance.equipment | xb_maintenance_approval:9 | - |
| Maintenance Request Count | `maintenance_request_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_maintenance_request_count` | - | xb_maintenance_approval:10 | - |
| Vehicle Request | `vehicle_request_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | vehicle.booking | xb_vehicle_booking_approval:8 | - |
| Vehicle Request Count | `vehicle_request_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_vehicle_request_count` | - | xb_vehicle_booking_approval:10 | - |
| Phone | `phone` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_vehicle_booking_approval:9 | - |
| Equipment Allocation Request | `equipment_request_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | equipment.allocation | xb_equipment_allocation_approval:8 | - |
| Equipment Category | `equipment_category_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | maintenance.equipment.category | xb_equipment_allocation_approval:9 | - |
| Return Equipment | `return_equipment_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | maintenance.equipment | xb_equipment_allocation_approval:10 | - |
| Equipment Request Count | `equipment_request_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_equipment_request_count` | - | xb_equipment_allocation_approval:11 | - |
| Material Requisition | `material_requisition_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | material.requisition | xb_material_requisition_approval:8 | - |
| Material Requisition Count | `material_requisition_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_material_requisition_count` | - | xb_material_requisition_approval:9 | - |
| - | `has_business_trip_expense` | Selection | Tùy chỉnh Xboss | - | - | - | related `approval_type_id.has_business_trip_expense` | - | xb_business_trip_approval:8 | - |
| - | `trip_request_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | employee.business.trip.request | xb_business_trip_approval:9 | - |
| - | `trip_request_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | approval.request.trip.line | xb_business_trip_approval:10 | - |
| Demand Department | `demand_department_id` | Many2one | Tùy chỉnh Xboss | - | True | lambda self: self.env.user.employee_id.department_id | - | hr.department | xb_hr_recruitment_approval:8 | - |
| Can Change Demand Department | `can_change_demand_dept` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_can_change_demand_dept` | - | xb_hr_recruitment_approval:14 | - |
| Requested Position | `job_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.job | xb_hr_recruitment_approval:15 | - |
| Hired Employees | `no_of_hired_employee` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_count_dept_employees` | - | xb_hr_recruitment_approval:19 | - |
| Expected Employees | `expected_employees` | Integer | Tùy chỉnh Xboss | - | True | 1 | - | - | xb_hr_recruitment_approval:23 | - |
| Date Expected | `date_expected` | Date | Tùy chỉnh Xboss | - | True | fields.Date.context_today | - | - | xb_hr_recruitment_approval:29 | - |
| Job Requirements | `requirements` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_recruitment_approval:34 | - |
| Job Description | `job_description` | Html | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_recruitment_approval:37 | - |
| Applicants | `applicant_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | hr.applicant | xb_hr_recruitment_approval:40 | - |
| Recruited Employees | `recruited_employee_ids` | One2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_recruited_employees` (lưu) | hr.employee | xb_hr_recruitment_approval:41 | - |
| # of Employees | `recruited_employees_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_count_recruited_employees` (lưu) | - | xb_hr_recruitment_approval:43 | - |
| Recruited Employees Rate | `recruited_employee_rate` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_recruited_employee_percentage` | - | xb_hr_recruitment_approval:44 | - |
| # of Applications | `applicants_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_count_applicants` (lưu) | - | xb_hr_recruitment_approval:45 | - |
| More than expected | `more_than_expected` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_more_than_expected` (lưu) | - | xb_hr_recruitment_approval:46 | - |
| Approval Await Timesheet Entries | `approval_await_timesheet_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_need_timesheets_approval` | account.analytic.line | xb_hr_overtime_timesheet_approval:7 | - |
| - | `need_timesheets_approval` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_need_timesheets_approval` | - | xb_hr_overtime_timesheet_approval:9 | - |
| Manual Attendance Planning | `manual_attendance_planning_ids` | One2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_manual_attendance_planning_ids` (lưu) | hr.manual.attendance | xb_hr_manual_attendance_planning_approvals:8 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `allocate_to` | button_context | 'employee' | xb_equipment_allocation_approval %(create_equipment_allocation_action)d |
| `applicants_count` | compute | ['applicant_ids'] | xb_hr_recruitment_approval |
| `approval_await_timesheet_ids` | compute | ['overtime_plan_ids.line_ids', 'type'] | xb_hr_overtime_timesheet_approval |
| `approval_id` | button_context | id | xb_maintenance_approval %(create_maintenance_request_action)d |
| `approval_id` | button_context | id | xb_vehicle_booking_approval %(create_vehicle_request_action)d |
| `approval_id` | button_context | id | xb_equipment_allocation_approval %(create_equipment_allocation_action)d |
| `approval_type_id` | action_context | active_id | xb_approvals approval_request_action_to_review_from_type |
| `approval_type_id` | action_context | active_id | xb_approvals approval_request_action_approved_from_type |
| `approval_type_id` | action_context | active_id | xb_approvals approval_type_2_request_all_action |
| `approval_type_image` | related | approval_type_id.image | - |
| `approved_date` | compute | ['approver_ids.state', 'approver_ids.required', 'forcing_approver_id', 'date_done'] | xb_approvals |
| `approver_ids` | compute | ['employee_id', 'approval_type_id'] | xb_approvals |
| `attachment_number` | compute | - | xb_approvals |
| `can_change_demand_dept` | compute | ['employee_id'] | xb_hr_recruitment_approval |
| `change_request_owner` | compute | ['request_owner_id', 'uid'] | xb_approvals |
| `company_id` | related | approval_type_id.company_id | - |
| `currency_id` | compute | ['company_id'] | xb_approvals |
| `date_expected` | field_default | fields.Date.context_today | xb_hr_recruitment_approval |
| `deadline` | compute | ['approval_type_id'] | xb_approvals |
| `demand_department_id` | field_default | lambda self: self.env.user.employee_id.department_id | xb_hr_recruitment_approval |
| `department_id` | compute | ['employee_id'] | xb_approvals |
| `description` | button_context | description | xb_maintenance_approval %(create_maintenance_request_action)d |
| `description` | button_context | description | xb_vehicle_booking_approval %(create_vehicle_request_action)d |
| `description` | button_context | description | xb_equipment_allocation_approval %(create_equipment_allocation_action)d |
| `employee_id` | field_default | lambda self: self.env.user.employee_id | xb_approvals |
| `employee_id` | button_context | employee_id | xb_maintenance_approval %(create_maintenance_request_action)d |
| `employee_id` | button_context | employee_id | xb_vehicle_booking_approval %(create_vehicle_request_action)d |
| `employee_id` | button_context | employee_id | xb_equipment_allocation_approval %(create_equipment_allocation_action)d |
| `equipment_category_id` | button_context | equipment_category_id | xb_equipment_allocation_approval %(create_equipment_allocation_action)d |
| `equipment_id` | button_context | equipment_id | xb_maintenance_approval %(create_maintenance_request_action)d |
| `equipment_request_count` | compute | - | xb_equipment_allocation_approval |
| `expected_employees` | field_default | 1 | xb_hr_recruitment_approval |
| `from_location` | button_context | location | xb_vehicle_booking_approval %(create_vehicle_request_action)d |
| `has_access_to_request` | compute | ['request_owner_id', 'uid'] | xb_approvals |
| `has_amount` | related | approval_type_id.has_amount | - |
| `has_business_trip_expense` | related | approval_type_id.has_business_trip_expense | - |
| `has_count` | related | approval_type_id.has_count | - |
| `has_date` | related | approval_type_id.has_date | - |
| `has_location` | related | approval_type_id.has_location | - |
| `has_number` | related | approval_type_id.has_number | - |
| `has_partner` | related | approval_type_id.has_partner | - |
| `has_payment_method` | related | approval_type_id.has_payment_method | - |
| `has_period` | related | approval_type_id.has_period | - |
| `has_product` | related | approval_type_id.has_product | - |
| `has_quantity` | related | approval_type_id.has_quantity | - |
| `has_reference` | related | approval_type_id.has_reference | - |
| `has_to_location` | related | approval_type_id.has_to_location | - |
| `job_description` | onchange | ['job_id'] | xb_hr_recruitment_approval _onchange_job_id |
| `last_approver_id` | compute | ['approver_ids.user_id', 'approver_ids.state'] | xb_approvals |
| `maintenance_request_count` | compute | - | xb_maintenance_approval |
| `manual_attendance_planning_ids` | compute | ['employee_id'] | xb_hr_manual_attendance_planning_approvals |
| `material_requisition_count` | compute | - | xb_material_requisition_approval |
| `minimum_approvals` | related | approval_type_id.minimum_approvals | - |
| `more_than_expected` | compute | ['expected_employees', 'recruited_employees_count'] | xb_hr_recruitment_approval |
| `my_state` | compute | ['uid', 'approver_ids.state'] | xb_approvals |
| `name` | create_override | - | xb_approvals |
| `name` | button_context | title | xb_vehicle_booking_approval %(create_vehicle_request_action)d |
| `name` | button_context | title | xb_equipment_allocation_approval %(create_equipment_allocation_action)d |
| `need_timesheets_approval` | compute | ['overtime_plan_ids.line_ids', 'type'] | xb_hr_overtime_timesheet_approval |
| `next_approver_id` | compute | ['approver_ids.user_id', 'approver_ids.state', 'approver_ids.required'] | xb_approvals |
| `no_of_hired_employee` | compute | ['job_id', 'demand_department_id'] | xb_hr_recruitment_approval |
| `number` | button_context | count | xb_vehicle_booking_approval %(create_vehicle_request_action)d |
| `phone` | create_override | - | cc1_vehicle_booking_approval |
| `phone` | onchange | ['employee_id'] | cc1_vehicle_booking_approval _onchange_employee_id |
| `progress` | compute | ['minimum_approvals', 'state', 'approver_ids.state'] | xb_approvals |
| `recruited_employee_ids` | compute | ['applicant_ids', 'applicant_ids.emp_id'] | xb_hr_recruitment_approval |
| `recruited_employee_rate` | compute | ['recruited_employees_count'] | xb_hr_recruitment_approval |
| `recruited_employees_count` | compute | ['recruited_employee_ids'] | xb_hr_recruitment_approval |
| `request_owner_id` | related | employee_id.user_id | - |
| `request_owner_id` | button_context | request_owner_id | xb_equipment_allocation_approval %(create_equipment_allocation_action)d |
| `requirements` | onchange | ['job_id'] | xb_hr_recruitment_approval _onchange_job_id |
| `requirer_description` | related | approval_type_id.requirer_description | - |
| `requirer_document` | related | approval_type_id.requirer_document | - |
| `sequential_approvals` | related | approval_type_id.sequential_approvals | - |
| `start_datetime` | button_context | date_start | xb_vehicle_booking_approval %(create_vehicle_request_action)d |
| `state` | field_default | new | xb_approvals |
| `state` | button_context | 'confirm' | xb_vehicle_booking_approval %(create_vehicle_request_action)d |
| `state` | compute | ['approver_ids.state', 'approver_ids.required', 'forcing_approver_id', 'date_done'] | xb_approvals |
| `stop_datetime` | button_context | date_end | xb_vehicle_booking_approval %(create_vehicle_request_action)d |
| `title` | field_default | - | cc1_vehicle_booking_approval |
| `to_location` | button_context | to_location | xb_vehicle_booking_approval %(create_vehicle_request_action)d |
| `type` | related | approval_type_id.type | - |
| `user_ids` | compute | ['approver_ids.user_id'] | xb_approvals |
| `vehicle_request_count` | compute | ['vehicle_request_ids'] | xb_vehicle_booking_approval |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_employee_id` | employee_id | phone | cc1_vehicle_booking_approval/models/approval_request.py:12 |
| `_onchange_job_id` | job_id | job_description, requirements | xb_hr_recruitment_approval/models/approval_request.py:100 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `department_id` | `_compute_department` | Có | employee_id | xb_approvals/models/approval_request.py:160 |
| `deadline` | `_compute_deadline` | Có | approval_type_id | xb_approvals/models/approval_request.py:138 |
| `state` | `_compute_state` | Có | approver_ids.state, approver_ids.required, forcing_approver_id, date_done | xb_approvals/models/approval_request.py:202 |
| `approved_date` | `_compute_state` | Có | approver_ids.state, approver_ids.required, forcing_approver_id, date_done | xb_approvals/models/approval_request.py:202 |
| `my_state` | `_compute_my_state` | Không | uid, approver_ids.state | xb_approvals/models/approval_request.py:197 |
| `progress` | `_compute_progress` | Không | minimum_approvals, state, approver_ids.state | xb_approvals/models/approval_request.py:254 |
| `has_access_to_request` | `_compute_has_access_to_request` | Không | request_owner_id, uid | xb_approvals/models/approval_request.py:304 |
| `change_request_owner` | `_compute_has_access_to_request` | Không | request_owner_id, uid | xb_approvals/models/approval_request.py:304 |
| `user_ids` | `_compute_approvers` | Có | approver_ids.user_id | xb_approvals/models/approval_request.py:282 |
| `last_approver_id` | `_compute_last_approver_id` | Có | approver_ids.user_id, approver_ids.state | xb_approvals/models/approval_request.py:287 |
| `next_approver_id` | `_compute_next_approver_id` | Có | approver_ids.user_id, approver_ids.state, approver_ids.required | xb_approvals/models/approval_request.py:298 |
| `attachment_number` | `_compute_attachment_number` | Không | - | xb_approvals/models/approval_request.py:142 |
| `currency_id` | `_compute_currency_id` | Có | company_id | xb_approvals/models/approval_request.py:155 |
| `approver_ids` | `_compute_approver_ids` | Có | employee_id, approval_type_id | xb_approvals/models/approval_request.py:172 |
| `maintenance_request_count` | `_compute_maintenance_request_count` | Không | - | xb_maintenance_approval/models/approval_request.py:18 |
| `vehicle_request_count` | `_compute_vehicle_request_count` | Không | vehicle_request_ids | xb_vehicle_booking_approval/models/approval_request.py:14 |
| `equipment_request_count` | `_compute_equipment_request_count` | Không | - | xb_equipment_allocation_approval/models/approval_request.py:27 |
| `material_requisition_count` | `_compute_material_requisition_count` | Không | - | xb_material_requisition_approval/models/approval_request.py:17 |
| `can_change_demand_dept` | `_compute_can_change_demand_dept` | Không | employee_id | xb_hr_recruitment_approval/models/approval_request.py:56 |
| `no_of_hired_employee` | `_compute_count_dept_employees` | Không | job_id, demand_department_id | xb_hr_recruitment_approval/models/approval_request.py:81 |
| `recruited_employee_ids` | `_compute_recruited_employees` | Có | applicant_ids, applicant_ids.emp_id | xb_hr_recruitment_approval/models/approval_request.py:64 |
| `recruited_employees_count` | `_compute_count_recruited_employees` | Có | recruited_employee_ids | xb_hr_recruitment_approval/models/approval_request.py:108 |
| `recruited_employee_rate` | `_compute_recruited_employee_percentage` | Không | recruited_employees_count | xb_hr_recruitment_approval/models/approval_request.py:113 |
| `applicants_count` | `_compute_count_applicants` | Có | applicant_ids | xb_hr_recruitment_approval/models/approval_request.py:121 |
| `more_than_expected` | `_compute_more_than_expected` | Có | expected_employees, recruited_employees_count | xb_hr_recruitment_approval/models/approval_request.py:73 |
| `approval_await_timesheet_ids` | `_compute_need_timesheets_approval` | Không | overtime_plan_ids.line_ids, type | xb_hr_overtime_timesheet_approval/models/approval_request.py:12 |
| `need_timesheets_approval` | `_compute_need_timesheets_approval` | Không | overtime_plan_ids.line_ids, type | xb_hr_overtime_timesheet_approval/models/approval_request.py:12 |
| `manual_attendance_planning_ids` | `_compute_manual_attendance_planning_ids` | Có | employee_id | xb_hr_manual_attendance_planning_approvals/models/approval_request.py:19 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_period` | date_start, date_end | The start date must be earlier than the end date. | xb_approvals/models/approval_request.py:132 |
| `_check_approver_ids` | approver_ids | You cannot assign the same approver multiple times on the same request. | xb_approvals/models/approval_request.py:312 |
| `_unlink_if_new` | - | You can only delete records which are in new status. | xb_approvals/models/approval_request.py:554 |
| `unlink_attachments` | - | - | xb_approvals/models/approval_request.py:560 |
| `_check_existing_request` | job_id, state | An existing request for this job position already exists | xb_hr_recruitment_approval/models/approval_request.py:137 |
| `check_timesheet_type` | approval_type_id, approval_request_line_ids | You can not create Timesheet Approval Request while type of Approval Type is not Timesheets | xb_hr_timesheet_approval/models/approval_request.py:9 |
| `_check_timesheet_line_ids` | approval_request_line_ids, approval_type_id | You can not create Timesheet Approval Request for multiple employees at a time! | xb_hr_timesheet_approval/models/approval_request.py:17 |
| SQL `expected_employees_check` | CHECK(expected_employees > 0) | Expected Employees must be greater than 0 | xb_hr_recruitment_approval/models/approval_request.py:5 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Submit | `action_confirm` | object | attachment_number < 1 or not approver_ids or state != 'new' | - | - | xb_approvals |
| Submit | `action_confirm` | object | attachment_number >= 1 or not approver_ids or state != 'new' | - | - | xb_approvals |
| Approve | `action_approve` | object | attachment_number < 1 or state in ['approved', 'refused', 'cancel'] or my_state != 'pending' | - | - | xb_approvals |
| Approve | `action_approve` | object | attachment_number >= 1 or state in ['approved', 'refused', 'cancel'] or my_state != 'pending' | - | - | xb_approvals |
| Refuse | `action_refuse` | object | state in ['approved', 'refused', 'cancel'] or my_state != 'pending' | - | - | xb_approvals |
| Withdraw | `action_withdraw` | object | state in ['new', 'done'] or my_state in ['waiting', 'pending', 'cancel'] or not my_state | - | - | xb_approvals |
| Back To New | `action_draft` | object | state != 'cancel' or not my_state and not has_access_to_request | - | - | xb_approvals |
| Cancel | `action_cancel` | object | state in ['new', 'cancel', 'done'] or not my_state and not has_access_to_request | - | - | xb_approvals |
| Force Approval | `action_force_approve` | object | state != 'pending' | xb_approvals.group_approval_officer | - | xb_approvals |
| Undo | `action_set_as_not_done` | object | state != 'done' | xb_approvals.group_approval_officer | - | xb_approvals |
| Mark as Done | `action_done` | object | state != 'approved' | xb_approvals.group_approval_officer | - | xb_approvals |
| - | `action_get_attachment_view` | object | attachment_number == 0 | - | - | xb_approvals |
| - | `action_approve` | - | - | - | - | xb_maintenance_approval |
| Create Maintenance Request | `%(create_maintenance_request_action)d` | action | state != 'approved' or type != 'maintenance_type' | maintenance.group_equipment_manager | - | xb_maintenance_approval |
| - | `action_view_maintenance_request` | object | type != 'maintenance_type' or maintenance_request_count == 0 | maintenance.group_equipment_manager | - | xb_maintenance_approval |
| - | `action_approve` | - | - | - | - | xb_vehicle_booking_approval |
| Create Vehicle Request | `%(create_vehicle_request_action)d` | action | state != 'approved' or type != 'vehicle_booking' | fleet.fleet_group_user | - | xb_vehicle_booking_approval |
| - | `action_view_vehicle_request` | object | type != 'vehicle_booking' or vehicle_request_count == 0 | - | - | xb_vehicle_booking_approval |
| - | `action_approve` | - | - | - | - | xb_equipment_allocation_approval |
| Create Equipment Allocation Request | `%(create_equipment_allocation_action)d` | action | state != 'approved' or type != 'equipment_allocation' | maintenance.group_equipment_manager | - | xb_equipment_allocation_approval |
| Go to Equipment Allocation | `action_view_return_equipment_allocation` | object | state != 'approved' or type != 'equipment_return' | maintenance.group_equipment_manager | - | xb_equipment_allocation_approval |
| - | `action_view_equipment_request` | object | type != 'equipment_allocation' or equipment_request_count == 0 | maintenance.group_equipment_manager | - | xb_equipment_allocation_approval |
| - | `action_approve` | - | - | - | - | xb_material_requisition_approval |
| Create Material Requisition | `action_create_material_requisition` | object | state != 'approved' or type != 'material_requisition' | xb_material_requisition.group_material_requisition_officer | - | xb_material_requisition_approval |
| - | `action_view_material_requisition` | object | type != 'material_requisition' or material_requisition_count == 0 | - | - | xb_material_requisition_approval |
| - | `action_view_trip_request` | object | type != 'business_trip' or not trip_request_id | - | - | xb_business_trip_approval |
| Employees Recruited | `action_view_employees` | object | type != 'recruitment' or not recruited_employees_count | - | - | xb_hr_recruitment_approval |
| Timesheets | `action_view_approval_timesheet_lines` | object | type != 'timesheets' | - | - | xb_hr_timesheet_approval |
| Choose Available Timesheets | `action_mass_timesheets_selection` | object | state != 'draft' | - | - | xb_hr_timesheet_approval |
| Clear Timesheets | `action_clear_timesheets` | object | state != 'draft' | - | - | xb_hr_timesheet_approval |
| Refuse | `action_refuse` | object | state not in ['confirm', 'validate'] | - | - | xb_hr_timesheet_approval |
| Cancel | `action_cancel` | object | state not in ['refuse', 'validate'] | - | - | xb_hr_timesheet_approval |
| Draft | `action_draft` | object | parent.state != 'draft' or not approval_state_exception | to_approvals.group_approval_team_leader | - | xb_hr_timesheet_approval |
| View approval await entries | `action_view_approval_await_timesheets` | object | - | - | - | xb_hr_overtime_timesheet_approval |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:357 | Không | - | date_confirmed, state | - | - | 3 | You have to add at least %s approvers to confirm your request.; You have to attach at lease one document.; This request needs to be approved by your manager. There is no manager linked to your employe | - |
| 2 | xb_maintenance_approval | Tùy chỉnh Xboss | models/approval_request.py:12 | Có | 1/0 | - | - | - | - | Equipment cannot be empty! | - |
| 3 | xb_equipment_allocation_approval | Tùy chỉnh Xboss | models/approval_request.py:13 | Có | 1/0 | - | - | - | - | Equipment Category cannot be empty!; Return Equipment cannot be empty!; The equipment to be returned is not allocated to any employee!; The equipment to be returned is not allocated to related employe | - |
| 4 | xb_material_requisition_approval | Tùy chỉnh Xboss | models/approval_request.py:11 | Có | 1/0 | - | - | - | - | Product cannot be empty! | - |
| 5 | xb_hr_manual_attendance_planning_approvals | Tùy chỉnh Xboss | models/approval_request.py:23 | Có | 1/0 | - | - | - | - | There is no manual attendance on the request for approval | - |

### `_after_state_change`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:229 | Không | - | - | - | - | - | - | - |
| 2 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval.py:51 | Có | 0/1 | - | - | - | - | - | - |
| 3 | xb_hr_manual_attendance_planning_approvals | Tùy chỉnh Xboss | models/approval_request.py:28 | Có | 0/1 | - | - | - | - | - | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:505 | Không | - | date_done, forcing_approver_id, state | - | - | 2 | Only requests that are not done can be canceled. | - |
| 2 | xb_business_trip_approval | Tùy chỉnh Xboss | models/approval_request.py:72 | Có | 0/2 | - | - | - | - | - | - |
| 3 | xb_hr_timesheet_approval | Tùy chỉnh Xboss | models/approval_request.py:66 | Có | 1/0 | - | - | - | 1 | - | - |

### `_action_force_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:469 | Không | - | forcing_approver_id, forcing_reason | - | - | - | - | gọi write |
| 2 | xb_business_trip_approval | Tùy chỉnh Xboss | models/approval_request.py:55 | Có | 0/1 | - | - | - | - | - | gọi _validate_and_generate_business_trip_expense_sheet |

### `action_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:438 | Không | - | state | - | - | 2 | - | gọi _ensure_can_approve |
| 2 | xb_business_trip_approval | Tùy chỉnh Xboss | models/approval_request.py:50 | Có | 0/2 | - | - | - | - | - | gọi _validate_and_generate_business_trip_expense_sheet |

### `action_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:512 | Không | - | date_done | - | - | 1 | - | - |
| 2 | xb_vehicle_booking_approval | Tùy chỉnh Xboss | models/approval_request.py:18 | Có | 1/0 | - | - | - | - | Please Confirm or Cancel Vehicle Request %(request_name)s. | - |

### `action_refuse`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:480 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_timesheet_approval | Tùy chỉnh Xboss | models/approval_request.py:58 | Có | 1/0 | - | - | - | 1 | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:521 | Có | 1/2 | name | tạo ? | - | - | Please define a sequence on the type "%s". | - |
| 2 | cc1_vehicle_booking_approval | Tùy chỉnh Xboss | models/approval_request.py:17 | Có | 1/0 | phone | tạo ? | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:533 | Có | 1/3 | - | - | - | - | - | - |
| 2 | xb_hr_overtime_timesheet_approval | Tùy chỉnh Xboss | models/approval_request.py:29 | Có | 0/2 | - | - | - | - | - | - |

### `_action_refuse`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:487 | Không | - | refuse_reason, state | - | - | 3 | - | - |

### `_cancel_activities`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:410 | Không | - | - | - | - | - | - | gọi _get_approval_activities |

### `_check_approver_ids`
Decorator: `api.constrains('approver_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:312 | Không | - | - | - | - | - | You cannot assign the same approver multiple times on the same request. | - |

### `_check_existing_request`
Decorator: `api.constrains('job_id', 'state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_approval | Tùy chỉnh Xboss | models/approval_request.py:137 | Không | - | - | - | - | 1 | An existing request for this job position already exists | - |

### `_check_is_owner`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:318 | Không | - | - | - | - | - | - | - |

### `_check_period`
Decorator: `api.constrains('date_start', 'date_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:132 | Không | - | - | - | - | - | The start date must be earlier than the end date. | - |

### `_check_timesheet_line_ids`
Decorator: `api.constrains('approval_request_line_ids', 'approval_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_approval | Tùy chỉnh Xboss | models/approval_request.py:17 | Không | - | - | - | - | - | You can not create Timesheet Approval Request for multiple employees at a time! | - |

### `_compute_approver_ids`
Decorator: `api.depends('employee_id', 'approval_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:172 | Không | - | approver_ids | tạo ? | - | - | - | - |

### `_compute_approvers`
Decorator: `api.depends('approver_ids.user_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:282 | Không | - | user_ids | - | - | - | - | - |

### `_compute_attachment_number`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:142 | Không | - | attachment_number | - | - | - | - | - |

### `_compute_can_change_demand_dept`
Decorator: `api.depends('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_approval | Tùy chỉnh Xboss | models/approval_request.py:56 | Không | - | can_change_demand_dept | - | - | - | - | - |

### `_compute_can_refuse`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_approval | Tùy chỉnh Xboss | models/approval_request.py:35 | Có | 0/2 | - | - | - | - | - | - |

### `_compute_can_validate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_approval | Tùy chỉnh Xboss | models/approval_request.py:24 | Có | 0/2 | - | - | - | - | - | - |

### `_compute_count_applicants`
Decorator: `api.depends('applicant_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_approval | Tùy chỉnh Xboss | models/approval_request.py:121 | Không | - | applicants_count | - | - | - | - | - |

### `_compute_count_dept_employees`
Decorator: `api.depends('job_id', 'demand_department_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_approval | Tùy chỉnh Xboss | models/approval_request.py:81 | Không | - | no_of_hired_employee | - | - | - | - | - |

### `_compute_count_recruited_employees`
Decorator: `api.depends('recruited_employee_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_approval | Tùy chỉnh Xboss | models/approval_request.py:108 | Không | - | recruited_employees_count | - | - | - | - | - |

### `_compute_currency_id`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:155 | Không | - | currency_id | - | - | - | - | - |

### `_compute_deadline`
Decorator: `api.depends('approval_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:138 | Không | - | deadline | - | - | - | - | - |

### `_compute_department`
Decorator: `api.depends('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:160 | Không | - | department_id | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('name', 'title')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:578 | Không | - | - | - | - | - | - | - |

### `_compute_equipment_request_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_equipment_allocation_approval | Tùy chỉnh Xboss | models/approval_request.py:27 | Không | - | equipment_request_count | - | - | - | - | - |

### `_compute_field_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:248 | Có | 0/1 | - | - | - | - | - | gọi _after_state_change |

### `_compute_has_access_to_request`
Decorator: `api.depends('request_owner_id')`, `api.depends_context('uid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:304 | Không | - | change_request_owner, has_access_to_request | - | - | - | - | - |

### `_compute_involve_employee_ids`
Decorator: `api.depends('approval_request_line_ids.timesheet_id.employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_approval | Tùy chỉnh Xboss | models/approval_request.py:32 | Có | 0/0 | - | - | - | - | - | - |

### `_compute_last_approver_id`
Decorator: `api.depends('approver_ids.user_id', 'approver_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:287 | Không | - | last_approver_id | - | - | - | - | - |

### `_compute_maintenance_request_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_maintenance_approval | Tùy chỉnh Xboss | models/approval_request.py:18 | Không | - | maintenance_request_count | - | - | - | - | - |

### `_compute_manual_attendance_planning_ids`
Decorator: `api.depends('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance_planning_approvals | Tùy chỉnh Xboss | models/approval_request.py:19 | Không | - | manual_attendance_planning_ids | - | - | - | - | - |

### `_compute_material_requisition_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_material_requisition_approval | Tùy chỉnh Xboss | models/approval_request.py:17 | Không | - | material_requisition_count | - | - | - | - | - |

### `_compute_more_than_expected`
Decorator: `api.depends('expected_employees', 'recruited_employees_count')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_approval | Tùy chỉnh Xboss | models/approval_request.py:73 | Không | - | more_than_expected | - | - | - | - | - |

### `_compute_my_state`
Decorator: `api.depends_context('uid')`, `api.depends('approver_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:197 | Không | - | my_state | - | - | - | - | - |

### `_compute_need_timesheets_approval`
Decorator: `api.depends('overtime_plan_ids.line_ids', 'type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_timesheet_approval | Tùy chỉnh Xboss | models/approval_request.py:12 | Không | - | approval_await_timesheet_ids, need_timesheets_approval | - | - | - | - | - |

### `_compute_next_approver_id`
Decorator: `api.depends('approver_ids.user_id', 'approver_ids.state', 'approver_ids.required')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:298 | Không | - | next_approver_id | - | - | - | - | gọi _get_next_approver |

### `_compute_progress`
Decorator: `api.depends('minimum_approvals', 'state', 'approver_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:254 | Không | - | progress | - | - | - | - | - |

### `_compute_recruited_employee_percentage`
Decorator: `api.depends('recruited_employees_count')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_approval | Tùy chỉnh Xboss | models/approval_request.py:113 | Không | - | recruited_employee_rate | - | - | - | - | - |

### `_compute_recruited_employees`
Decorator: `api.depends('applicant_ids', 'applicant_ids.emp_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_approval | Tùy chỉnh Xboss | models/approval_request.py:64 | Không | - | recruited_employee_ids | - | - | - | - | - |

### `_compute_state`
Decorator: `api.depends('approver_ids.state', 'approver_ids.required', 'forcing_approver_id', 'date_done')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:202 | Không | - | approved_date, state | - | - | - | - | - |

### `_compute_vehicle_request_count`
Decorator: `api.depends('vehicle_request_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_vehicle_booking_approval | Tùy chỉnh Xboss | models/approval_request.py:14 | Không | - | vehicle_request_count | - | - | - | - | - |

### `_employee_id_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:15 | Không | - | - | - | - | - | - | - |

### `_ensure_can_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:418 | Không | - | - | - | - | - | You cannot approve before the previous approver. | - |

### `_expand_states`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:150 | Không | - | - | - | - | - | - | - |

### `_generate_business_trip_expense_sheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_business_trip_approval | Tùy chỉnh Xboss | models/approval_request.py:29 | Không | - | trip_request_id | tạo employee.business.trip.request | - | 1 | - | gọi _get_business_trip_request_data,write |

### `_get_approval_activities`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:413 | Không | - | - | - | - | - | - | ref xb_approvals.mail_act_approval |

### `_get_business_trip_request_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_business_trip_approval | Tùy chỉnh Xboss | models/approval_request.py:12 | Không | - | - | - | - | - | - | - |

### `_get_involve_employees`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_approval | Tùy chỉnh Xboss | models/approval_request.py:42 | Có | 1/1 | - | - | - | - | - | - |

### `_get_next_approver`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:323 | Không | - | - | - | - | - | - | - |

### `_get_timesheet_can_approve_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_approval | Tùy chỉnh Xboss | models/approval_request.py:89 | Không | - | - | - | - | - | - | - |

### `_get_user_approval_activities`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:407 | Không | - | - | - | - | - | - | gọi _get_approval_activities |

### `_name_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:594 | Có | 3/0 | - | - | - | - | - | - |

### `_on_request_approved`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:236 | Không | - | approved_date | - | - | - | - | - |

### `_on_request_canceled`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:242 | Không | - | - | - | - | - | - | - |

### `_on_request_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:245 | Không | - | - | - | - | - | - | - |

### `_on_request_refused`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:239 | Không | - | - | - | - | - | - | - |

### `_onchange_employee_id`
Decorator: `api.onchange('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_vehicle_booking_approval | Tùy chỉnh Xboss | models/approval_request.py:12 | Không | - | phone | - | - | - | - | - |

### `_onchange_job_id`
Decorator: `api.onchange('job_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_approval | Tùy chỉnh Xboss | models/approval_request.py:100 | Không | - | job_description, requirements | - | - | - | - | - |

### `_search_my_state`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:331 | Không | - | - | - | - | - | Operator `%s` not supported. | - |

### `_selection_target_model`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval.py:20 | Không | - | - | - | - | - | - | - |

### `_unlink_if_new`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:554 | Không | - | - | - | - | - | You can only delete records which are in new status. | - |

### `_update_next_approvers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:422 | Không | - | - | - | - | 1 | - | - |

### `_validate_and_generate_business_trip_expense_sheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_business_trip_approval | Tùy chỉnh Xboss | models/approval_request.py:38 | Không | - | - | - | - | - | - | gọi _generate_business_trip_expense_sheet |

### `action_clear_timesheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_approval | Tùy chỉnh Xboss | models/approval_request.py:74 | Không | - | - | - | - | 2 | The status of the timesheet entries and their corresponding approval requests must be Draft! | - |

### `action_create_material_requisition`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_material_requisition_approval | Tùy chỉnh Xboss | models/approval_request.py:21 | Không | - | - | - | - | - | - | - |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:515 | Không | - | state | - | - | - | You can only reset requests that are in cancel status. | - |

### `action_force_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:448 | Không | - | - | - | - | - | Only users who are members of the group `%s` can force approval. Please contact your administrator.; You can only force approve requests that are in 'Submitted' status. | ref xb_approvals.group_approval_officer; gọi action_force_approve_with_reason |

### `action_force_approve_with_reason`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:456 | Không | - | - | - | - | - | - | mở approval.request.confirm |

### `action_get_attachment_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:343 | Không | - | context, domain, flags, views | - | - | - | - | - |

### `action_mass_timesheets_selection`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_approval | Tùy chỉnh Xboss | models/approval_request.py:99 | Không | - | - | - | - | - | - | gọi _get_timesheet_can_approve_domain |

### `action_print_business_trip_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_business_trip_approval | Tùy chỉnh Xboss | models/approval_request.py:68 | Không | - | - | - | - | - | - | - |

### `action_set_as_not_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:473 | Không | - | date_done | - | - | - | Only users who are members of the group `%s` can set as not done. Please contact your administrator. | ref xb_approvals.group_approval_officer; gọi write |

### `action_validate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_approval | Tùy chỉnh Xboss | models/approval_request.py:125 | Có | 0/2 | - | - | - | 1 | Please select an existing job or contact your administrator for further help. | - |

### `action_view_approval_await_timesheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_timesheet_approval | Tùy chỉnh Xboss | models/approval_request.py:22 | Không | - | context, domain, view_id | - | - | - | - | ref hr_timesheet.timesheet_view_tree_user |

### `action_view_approval_timesheet_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_approval | Tùy chỉnh Xboss | models/approval_request.py:51 | Không | - | - | - | - | - | - | - |

### `action_view_employees`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_approval | Tùy chỉnh Xboss | models/approval_request.py:145 | Không | - | - | - | - | - | - | - |

### `action_view_equipment_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_equipment_allocation_approval | Tùy chỉnh Xboss | models/approval_request.py:31 | Không | - | - | - | - | - | - | - |

### `action_view_maintenance_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_maintenance_approval | Tùy chỉnh Xboss | models/approval_request.py:22 | Không | - | - | - | - | - | - | - |

### `action_view_material_requisition`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_material_requisition_approval | Tùy chỉnh Xboss | models/approval_request.py:38 | Không | - | - | - | - | - | - | - |

### `action_view_return_equipment_allocation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_equipment_allocation_approval | Tùy chỉnh Xboss | models/approval_request.py:43 | Không | - | - | - | - | - | The equipment to be returned is not allocated to related employee! | - |

### `action_view_trip_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_business_trip_approval | Tùy chỉnh Xboss | models/approval_request.py:59 | Không | - | - | - | - | - | - | - |

### `action_view_vehicle_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_vehicle_booking_approval | Tùy chỉnh Xboss | models/approval_request.py:28 | Không | - | - | - | - | - | - | mở ir.actions.client |

### `action_withdraw`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:497 | Không | - | state | - | - | 1 | - | - |

### `add_follower`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:572 | Không | - | - | - | - | - | - | - |

### `check_timesheet_type`
Decorator: `api.constrains('approval_type_id', 'approval_request_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_approval | Tùy chỉnh Xboss | models/approval_request.py:9 | Không | - | - | - | - | - | You can not create Timesheet Approval Request while type of Approval Type is not Timesheets | - |

### `finalize_related_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval.py:35 | Không | - | - | - | - | - | - | gọi update_source_obj |

### `get_next_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval.py:39 | Không | - | - | - | - | - | - | - |

### `open_request`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval.py:129 | Không | - | - | - | - | - | - | mở approval.request |

### `set_approved`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval.py:79 | Không | - | - | - | - | 1 | - | gọi finalize_related_document,get_next_move |

### `set_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval.py:71 | Không | - | - | - | - | - | - | gọi update_source_obj |

### `set_pending`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval.py:63 | Không | - | - | - | - | - | - | gọi update_source_obj |

### `set_refused`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval.py:111 | Không | - | - | - | - | - | - | gọi update_source_obj |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:568 | Có | 1/0 | - | - | - | - | - | - |

### `unlink_attachments`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/approval_request.py:560 | Không | - | - | - | - | - | - | - |

### `update_source_obj`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals_configuration | Tùy chỉnh Xboss | models/multi_approval.py:24 | Không | - | x_approval_status | - | - | - | - | message_post; gọi write |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| approval_request_action_to_review_from_type | Approvals to review | tree,form,kanban | [('approver_ids.user_id', '=', uid), ('state', '=', 'pending'), ('approval_type_id', '=', active_id)] | { 				'default_approval_type_id': active_id, 			} | xb_approvals |
| approval_request_action_approved_from_type | Approvals to review | tree,form,kanban | [('approver_ids.user_id', '=', uid), ('state', '=', 'approved'), ('approval_type_id', '=', active_id)] | { 				'default_approval_type_id': active_id, 			} | xb_approvals |
| approval_request_action | My Requests | kanban,tree,form | [('request_owner_id','=',uid)] | - | xb_approvals |
| approval_type_2_request_all_action | Approval Requests | kanban,tree,form | [('approval_type_id', '=', active_id)] | { 				'default_approval_type_id': active_id, 			} | xb_approvals |
| approval_request_action_to_review | Approvals to Review | tree,form,kanban | ['&',('approver_ids.user_id','=',uid),('state','=','pending')] | - | xb_approvals |
| approval_request_action_all | All Approvals | tree,form,kanban | - | - | xb_approvals |
| action_view_recruitment_approval_from_job | Recruitment Approvals | tree,form,kanban | [('job_id', '=', active_id)] | - | xb_hr_recruitment_approval |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| approval_request_menu_my | My Requests | - | - | xb_approvals |
| approval_request_to_review_menu | Approvals to Review | - | - | xb_approvals |
| approval_request_menu | All Approvals | - | - | xb_approvals |

## Báo cáo in

không có

## Cron

không có

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_open_request | Open My Approval Requests | code | xb_approvals.model_approval_request | xb_approvals_configuration |

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| approval_request_follower_rule | Approval Request: followers | [('message_partner_ids', 'in', [user.partner_id.id])] | ['base.group_user'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | xb_approvals |
| approval_request_employee_rule | Approval Request: request owner | [('request_owner_id', '=', user.id)] | ['base.group_user'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | xb_approvals |
| approval_request_request_approver_rule | Approval Request: request approver rule | ['\|',                                         ('request_owner_id', '=', user.id),                                         ('approver_ids.user_id','=', user.id)] | ['base.group_user'] | {'read': '1', 'write': '1', 'create': '1', 'unlink': '0'} | xb_approvals |
| approval_request_write_request_owner_rule | Approval Request: Request Owner create/edit To Submit | [('request_owner_id','=', user.id), ('state', '=', 'new')] | ['base.group_user'] | {'read': '0', 'write': '1', 'create': '1', 'unlink': '0'} | xb_approvals |
| approval_request_unlink_request_owner_rule | Approval Request: unlink request owner rule | [('request_owner_id', '=', user.id), ('state', 'in', ['cancel', 'new'])] | ['base.group_user'] | {'read': '0', 'write': '0', 'create': '0', 'unlink': '1'} | xb_approvals |
| approver_request_officer_rule | Approval Request: Officer | [(1, '=', 1)] | ['group_approval_officer'] | {'read': '1', 'write': '1', 'create': '1', 'unlink': '0'} | xb_approvals |
| approval_request_officer_unlink | Approval Request: user unlink | [('state','=','cancel')] | ['group_approval_officer'] | {'read': '0', 'write': '0', 'create': '0', 'unlink': '1'} | xb_approvals |
| approval_request_manager_all | Approval Request: Admin | [(1, '=', 1)] | ['xb_approvals.group_approval_admin'] | {'read': '1', 'write': '1', 'create': '1', 'unlink': '1'} | xb_approvals |
| approval_comp_rule | Approval - Multi-company rule | [('company_id', 'in', company_ids)] | - | - | xb_approvals |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | RWCD | xb_approvals |
| `group_approval_officer` | RWCD | xb_approvals |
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

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | xb_approvals/models/approval_request.py:357 action_confirm | Chạy quyền hệ thống (3 chỗ) |
| env_ref | Trung bình | xb_approvals/models/approval_request.py:413 _get_approval_activities | Tham chiếu cứng: xb_approvals.mail_act_approval |
| sudo | Trung bình | xb_approvals/models/approval_request.py:422 _update_next_approvers | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approvals/models/approval_request.py:438 action_approve | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_approvals/models/approval_request.py:448 action_force_approve | Tham chiếu cứng: xb_approvals.group_approval_officer |
| env_ref | Trung bình | xb_approvals/models/approval_request.py:473 action_set_as_not_done | Tham chiếu cứng: xb_approvals.group_approval_officer |
| sudo | Trung bình | xb_hr_timesheet_approval/models/approval_request.py:58 action_refuse | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approvals/models/approval_request.py:487 _action_refuse | Chạy quyền hệ thống (3 chỗ) |
| sudo | Trung bình | xb_approvals/models/approval_request.py:497 action_withdraw | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approvals/models/approval_request.py:505 action_cancel | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_timesheet_approval/models/approval_request.py:66 action_cancel | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approvals/models/approval_request.py:512 action_done | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approvals_configuration/models/multi_approval.py:79 set_approved | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_business_trip_approval/models/approval_request.py:29 _generate_business_trip_expense_sheet | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_recruitment_approval/models/approval_request.py:125 action_validate | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_recruitment_approval/models/approval_request.py:137 _check_existing_request | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_timesheet_approval/models/approval_request.py:74 action_clear_timesheets | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_hr_overtime_timesheet_approval/models/approval_request.py:22 action_view_approval_await_timesheets | Tham chiếu cứng: hr_timesheet.timesheet_view_tree_user |
| stacked_overrides | Trung bình | action_confirm | 5 module Xboss lần lượt ghi đè hàm này (xb_approvals, xb_maintenance_approval, xb_equipment_allocation_approval, xb_material_requisition_approval, xb_hr_manual_attendance_planning_approvals); chỉ bản  |
| sensitive_button_no_group | Trung bình | xb_approvals/views/approval_request_views.xml approval_request_view_form | Nút Submit (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_approvals/views/approval_request_views.xml approval_request_view_form | Nút Submit (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_approvals/views/approval_request_views.xml approval_request_view_form | Nút Approve (action_approve) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_approvals/views/approval_request_views.xml approval_request_view_form | Nút Approve (action_approve) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_approvals/views/approval_request_views.xml approval_request_view_form | Nút Back To New (action_draft) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_approvals/views/approval_request_views.xml approval_request_view_form | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_maintenance_approval/views/approval_request_views.xml approval_request_view_form | Nút action_approve (action_approve) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_vehicle_booking_approval/views/approval_request_views.xml approval_request_vehicle_view_form | Nút action_approve (action_approve) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_equipment_allocation_approval/views/approval_request_views.xml approval_request_view_form | Nút action_approve (action_approve) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_material_requisition_approval/views/approval_request_views.xml approval_request_view_form | Nút action_approve (action_approve) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_hr_timesheet_approval/views/approval_request_views.xml approval_request_view_form | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | xb_approvals/models/approval_request.py:57 | Trường date_done không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approvals/models/approval_request.py:76 | Trường change_request_owner không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approvals/models/approval_request.py:94 | Trường attachment_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approvals/models/approval_request.py:126 | Trường requirer_document không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approvals/models/approval_request.py:129 | Trường sequential_approvals không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approvals_configuration/models/multi_approval.py:17 | Trường origin_ref không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_maintenance_approval/models/approval_request.py:8 | Trường maintenance_request_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_vehicle_booking_approval/models/approval_request.py:8 | Trường vehicle_request_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_equipment_allocation_approval/models/approval_request.py:8 | Trường equipment_request_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_material_requisition_approval/models/approval_request.py:8 | Trường material_requisition_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_recruitment_approval/models/approval_request.py:19 | Trường no_of_hired_employee không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_recruitment_approval/models/approval_request.py:41 | Trường recruited_employee_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_recruitment_approval/models/approval_request.py:45 | Trường applicants_count không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_recruitment_approval/models/approval_request.py:46 | Trường more_than_expected không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_overtime_timesheet_approval/models/approval_request.py:7 | Trường approval_await_timesheet_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_manual_attendance_planning_approvals/models/approval_request.py:8 | Trường manual_attendance_planning_ids không có trên view nào đã quét |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Submit

- Điểm vào: Submit (hàm action_confirm)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_approvals (models/approval_request.py:357), Tùy chỉnh Xboss, không gọi super
  2. xb_maintenance_approval (models/approval_request.py:12), Tùy chỉnh Xboss, gọi super
  3. xb_equipment_allocation_approval (models/approval_request.py:13), Tùy chỉnh Xboss, gọi super
  4. xb_material_requisition_approval (models/approval_request.py:11), Tùy chỉnh Xboss, gọi super
  5. xb_hr_manual_attendance_planning_approvals (models/approval_request.py:23), Tùy chỉnh Xboss, gọi super
- Báo lỗi: You have to add at least %s approvers to confirm your request.; You have to attach at lease one document.; This request needs to be approved by your manager. There is no manager linked to your employee profile.; This request needs to be approved by your manager. There is no user linked to your manager.; This request needs to be approved by your manager. Your manager is not in the approvers list.; This request needs to be approved by the department manager. There is no manager linked to the department.; This request needs to be approved by the department manager. There is no user linked to the department manager.; This request needs to be approved by the department manager. The department manager is not in the approvers list.; This request needs to be approved by the chief officer. There is no parent department linked to the department.; This request needs to be approved by the chief officer. There is no manager linked to the parent department.; This request needs to be approved by the chief officer. There is no user linked to the parent department manager.; This request needs to be approved by the chief officer. The chief officer is not in the approvers list.
- Chạy quyền hệ thống (sudo) ở: xb_approvals:357
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Cancel

- Điểm vào: Cancel (hàm action_cancel)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_approvals (models/approval_request.py:505), Tùy chỉnh Xboss, không gọi super
  2. xb_business_trip_approval (models/approval_request.py:72), Tùy chỉnh Xboss, gọi super
  3. xb_hr_timesheet_approval (models/approval_request.py:66), Tùy chỉnh Xboss, gọi super
- Báo lỗi: Only requests that are not done can be canceled.
- Chạy quyền hệ thống (sudo) ở: xb_approvals:505, xb_hr_timesheet_approval:66
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Mark as Done

- Điểm vào: Mark as Done (hàm action_done)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_approvals (models/approval_request.py:512), Tùy chỉnh Xboss, không gọi super
  2. xb_vehicle_booking_approval (models/approval_request.py:18), Tùy chỉnh Xboss, gọi super
- Báo lỗi: Please Confirm or Cancel Vehicle Request %(request_name)s.
- Chạy quyền hệ thống (sudo) ở: xb_approvals:512
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Refuse

- Điểm vào: Refuse (hàm action_refuse)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_approvals (models/approval_request.py:480), Tùy chỉnh Xboss, không gọi super
  2. xb_hr_timesheet_approval (models/approval_request.py:58), Tùy chỉnh Xboss, gọi super
- Chạy quyền hệ thống (sudo) ở: xb_hr_timesheet_approval:58
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Approve

- Điểm vào: Approve (hàm action_approve)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_approvals (models/approval_request.py:438), Tùy chỉnh Xboss, không gọi super
  2. xb_business_trip_approval (models/approval_request.py:50), Tùy chỉnh Xboss, gọi super
- Hàm phụ được gọi: _ensure_can_approve; _validate_and_generate_business_trip_expense_sheet
- Chạy quyền hệ thống (sudo) ở: xb_approvals:438
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Go to Equipment Allocation

- Điểm vào: Go to Equipment Allocation (hàm action_view_return_equipment_allocation)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_equipment_allocation_approval (models/approval_request.py:43), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: The equipment to be returned is not allocated to related employee!
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Undo

- Điểm vào: Undo (hàm action_set_as_not_done)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_approvals (models/approval_request.py:473), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: Only users who are members of the group `%s` can set as not done. Please contact your administrator.
- Hàm phụ được gọi: write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Force Approval

- Điểm vào: Force Approval (hàm action_force_approve)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_approvals (models/approval_request.py:448), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: Only users who are members of the group `%s` can force approval. Please contact your administrator.; You can only force approve requests that are in 'Submitted' status.
- Hàm phụ được gọi: action_force_approve_with_reason
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
