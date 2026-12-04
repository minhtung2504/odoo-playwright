# Hồ sơ kỹ thuật: `company.property`

Mô tả: Company Properties  
Loại: model  
Thuộc tính: _rec_name=company_id, _description=Company Properties

## Số liệu

- Trường: 28 (Xboss 28, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 6, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_company_property | Tùy chỉnh Xboss | define | models/company_property.py:4 |
| hotfix_xb_quality_notification | Tùy chỉnh Xboss | extend | models/company_property.py:4 |
| xb_hr_employee_birthday | Tùy chỉnh Xboss | extend | models/company_property.py:4 |
| xb_sign_mysign_companies | Tùy chỉnh Xboss | extend | models/company_property.py:3 |
| hotfix_golive_ce | Tùy chỉnh Xboss | extend | models/company_property.py:4 |
| cc1_hcm_recruitment_survey | Tùy chỉnh Xboss | extend | models/company_property.py:4 |
| xb_job_costing_management | Tùy chỉnh Xboss | extend | models/company_property.py:5 |
| xb_job_costing_management_foreign_trade | Tùy chỉnh Xboss | extend | models/company_property.py:5 |
| xb_project_audit | Tùy chỉnh Xboss | extend | models/company_property.py:7 |
| deliverable_payment_plan | Tùy chỉnh Xboss | extend | models/company_property.py:4 |
| hotfix_xb_project_audit | Tùy chỉnh Xboss | extend | models/company_property.py:7 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.company | xb_company_property:10 | - |
| Disable material test notifications | `disable_material_test_notification` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | hotfix_xb_quality_notification:7 | - |
| Material test notification exception projects | `material_test_notification_project_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | project.project | hotfix_xb_quality_notification:9 | - |
| Disable work test notifications | `disable_work_test_notification` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | hotfix_xb_quality_notification:17 | - |
| Work test notification exception projects | `work_test_notification_project_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | project.project | hotfix_xb_quality_notification:19 | - |
| Notify Employee Birthday | `notify_birthday` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_hr_employee_birthday:7 | - |
| HR Managers | `hr_manager_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.employee | xb_hr_employee_birthday:8 | - |
| MySign Group Name | `mysign_group_name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_sign_mysign_companies:6 | - |
| MySign Group ID | `mysign_group_id` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_sign_mysign_companies:7 | - |
| MySign Group ISDN | `mysign_group_isdn` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_sign_mysign_companies:8 | - |
| MySign Group Tax Code | `mysign_group_tax_code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_sign_mysign_companies:9 | - |
| Root Workspace Data | `root_workspace_data` | Serialized | Tùy chỉnh Xboss | - | - | - | - | - | hotfix_golive_ce:7 | - |
| Incoming Workspace | `incoming_workspace_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | document.workspace | hotfix_golive_ce:8 | - |
| Outgoing Workspace | `outgoing_workspace_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | document.workspace | hotfix_golive_ce:14 | - |
| Internal Workspace | `internal_workspace_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | document.workspace | hotfix_golive_ce:20 | - |
| Chairman Outgoing Workspace | `chairman_outgoing_workspace_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | document.workspace | hotfix_golive_ce:26 | - |
| Company Outgoing Workspace | `company_outgoing_workspace_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | document.workspace | hotfix_golive_ce:32 | - |
| Documentary Sent Task Data | `documentary_sent_task_data` | Serialized | Tùy chỉnh Xboss | - | - | - | - | - | hotfix_golive_ce:39 | - |
| Sent Task Project | `documentary_sent_task_project_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.project | hotfix_golive_ce:40 | - |
| Sent Task Creator | `documentary_sent_task_creator_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | hotfix_golive_ce:46 | - |
| Sent Task Report To | `documentary_sent_task_report_to_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.partner | hotfix_golive_ce:51 | - |
| Action Report Assess Applicant Result | `action_report_assess_applicant_result_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.ref('cc1_hcm_recruitment_survey.action_report_recruiment_assess_applicant', raise_if_not_found=False) | - | ir.actions.report | cc1_hcm_recruitment_survey:7 | - |
| Blanket Order Agreement Type | `bo_requisition_type_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.ref('purchase_requisition.type_single', raise_if_not_found=False) | - | purchase.requisition.type | xb_job_costing_management:8 | - |
| Blanket Order Operation Type | `bo_picking_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.picking.type | xb_job_costing_management:11 | - |
| CDI Clearing Accounts | `cdi_counterpart_account_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_job_costing_management_foreign_trade:8 | - |
| Allow Updating Past Plan | `allow_create_past_audit_plan` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_project_audit:10 | hotfix_xb_project_audit |
| Deliverable Dashboard Default Project | `deliverable_dashboard_default_project_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.project | deliverable_payment_plan:7 | - |
| Deliverable Dashboard Validation Percentage | `deliverable_dashboard_validation_percentage` | Integer | Tùy chỉnh Xboss | - | - | 90 | - | - | deliverable_payment_plan:13 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `action_report_assess_applicant_result_id` | field_default | lambda self: self.env.ref('cc1_hcm_recruitment_survey.action_report_recruiment_assess_applicant', raise_if_not_found=False) | cc1_hcm_recruitment_survey |
| `allow_create_past_audit_plan` | field_default | - | hotfix_xb_project_audit |
| `bo_requisition_type_id` | field_default | lambda self: self.env.ref('purchase_requisition.type_single', raise_if_not_found=False) | xb_job_costing_management |
| `deliverable_dashboard_validation_percentage` | field_default | 90 | deliverable_payment_plan |
| `notify_birthday` | field_default | - | xb_hr_employee_birthday |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_mysign_group_config`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sign_mysign_companies | Tùy chỉnh Xboss | models/company_property.py:11 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| company_property_action | Company Properties | tree,form | - | - | xb_company_property |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| company_property_menu | Company Properties | base.menu_ir_property | - | xb_company_property |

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
| `base.group_erp_manager` | RW-- | xb_company_property |
| `(mọi người)` | R--- | xb_company_property |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_erp_manager` | Access Rights | group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_hr_employee_birthday/models/company_property.py:7 | Trường notify_birthday không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_employee_birthday/models/company_property.py:8 | Trường hr_manager_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_golive_ce/models/company_property.py:7 | Trường root_workspace_data không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management/models/company_property.py:8 | Trường bo_requisition_type_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management/models/company_property.py:11 | Trường bo_picking_type_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management_foreign_trade/models/company_property.py:8 | Trường cdi_counterpart_account_ids không có trên view nào đã quét |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: oris_hub, xb_quality_material_acceptance, xb_quality_work_acceptance
