# Hồ sơ kỹ thuật: `workflow.config`

Mô tả: Workflow Config  
Loại: model  
Kế thừa: `mail.thread`  
Thuộc tính: _description=Workflow Config, _order=sequence, id

## Số liệu

- Trường: 69 (Xboss 69, chuẩn bị sửa 0)
- Hàm: 40 (ghi đè hàm chuẩn 0, ghi đè không gọi super 1)
- Nút: 9 (Xboss 9); báo cáo 0; cron 0; record rule 2
- Phát hiện: {'Cao': 2, 'Trung bình': 13, 'Thấp': 5, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_workflow | Tùy chỉnh Xboss | define | models/workflow_config.py:10 |
| hotfix_xb_approval_12 | Tùy chỉnh Xboss | extend | models/workflow_config.py:7 |
| xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | extend | models/workflow_config.py:7 |
| cc1_approval_report | Tùy chỉnh Xboss | extend | models/workflow_config.py:7 |
| hotfix_approval_accountant | Tùy chỉnh Xboss | extend | models/workflow_config.py:4 |
| hotfix_xb_approval_8 | Tùy chỉnh Xboss | extend | models/workflow_config.py:5 |
| hotfix_xb_approval_38 | Tùy chỉnh Xboss | extend | models/workflow_config.py:4 |
| xb_approval_project | Tùy chỉnh Xboss | extend | models/workflow_config.py:4 |
| xb_hr_expense_payment_widget | Tùy chỉnh Xboss | extend | models/workflow_config.py:4 |
| hotfix_approval_payment_widget | Tùy chỉnh Xboss | extend | models/workflow_config.py:4 |
| hotfix_approval_payment_widget_6 | Tùy chỉnh Xboss | extend | models/workflow_config.py:4 |
| hotfix_xb_approval_19 | Tùy chỉnh Xboss | extend | models/workflow_config.py:4 |
| hotfix_approval_payment_widget_3 | Tùy chỉnh Xboss | extend | models/workflow_config.py:4 |
| cc1_approval | Tùy chỉnh Xboss | extend | models/workflow_config.py:4 |
| hotfix_xb_approval_42 | Tùy chỉnh Xboss | extend | models/workflow_config.py:4 |
| hotfix_xb_hr_expense_advance_opening_2 | Tùy chỉnh Xboss | extend | models/workflow_config.py:4 |
| cc1_joint_venture_agreement | Tùy chỉnh Xboss | extend | models/workflow_config.py:4 |
| hotfix_xb_approval_34 | Tùy chỉnh Xboss | extend | models/workflow_config.py:4 |
| hotfix_xb_hr_expense_emp_adv_request_2 | Tùy chỉnh Xboss | extend | model/workflow_config.py:4 |
| xb_approval_dashboard | Tùy chỉnh Xboss | extend | models/workflow_config.py:8 |
| xb_account_approval_invoice_auto_fetch | Tùy chỉnh Xboss | extend | models/workflow_config.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Workflow Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_workflow:16 | - |
| Active | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_workflow:17 | xb_workflow |
| Image | `image` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | xb_workflow:18 | - |
| Module ID | `model_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | ir.model | xb_workflow:19 | - |
| Model Name | `model` | Char | Tùy chỉnh Xboss | - | True | - | related `model_id.model` | - | xb_workflow:21 | - |
| Category | `category_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | workflow.config.category | xb_workflow:22 | - |
| Workflow | `workflow_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | workflow.base | xb_workflow:23 | - |
| Code | `code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_workflow:24 | - |
| Sequence | `sequence` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_workflow:25 | - |
| Type | `type` | Selection | Tùy chỉnh Xboss | - | - | none | - | `none` = General | xb_workflow:26 | xb_hr_expense_employee_advance_request |
| Description | `description` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_workflow:27 | - |
| Active Workflow | `isActive` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_isActive` (lưu) | - | xb_workflow:29 | - |
| Requirement | `requirement_template_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | workflow.config.requirement.template | xb_workflow:30 | - |
| - | `domain` | Text | Tùy chỉnh Xboss | - | - | [] | - | - | xb_workflow:31 | - |
| Allowed Groups | `groups_id` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.groups | xb_workflow:32 | - |
| Allowed Users | `user_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_workflow:35 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.company | xb_workflow:38 | - |
| Requirement Count | `requirement_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_requirement_count` | - | xb_workflow:39 | - |
| Allow Create | `allow_create` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_workflow:40 | - |
| Related Count | `related_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_related_count` | - | xb_workflow:41 | - |
| Allowed Companies | `company_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.company | xb_workflow:42 | - |
| Revision of | `parent_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | workflow.config | xb_workflow:45 | - |
| Revision Count | `revision_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_revision_count` | - | xb_workflow:46 | - |
| Revisions | `child_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | workflow.config | xb_workflow:47 | - |
| Automatic | `automatic` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_workflow:48 | - |
| Field Workflow | `field_wf_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | ir.model.fields | xb_workflow:49 | - |
| Filter Models | `filter_model_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | ir.model | xb_workflow:50 | - |
| Filter Account Prefix | `filter_account_prefix` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_workflow:52 | - |
| User Manual Link | `user_manual_url` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_workflow:54 | - |
| Display in Page | `position_page` | Integer | Tùy chỉnh Xboss | - | - | 1 | - | - | xb_workflow:55 | - |
| Paid By | `paid_by` | Selection | Tùy chỉnh Xboss | - | - | company_account | - | `own_account` = Employee; `company_account` = Company | xb_hr_expense_employee_advance_request:19 | - |
| Corresponding Account | `reimbursement_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_hr_expense_employee_advance_request:23 | - |
| Minimum Payment Cycle Days | `minimum_payment_cycle_days` | Integer | Tùy chỉnh Xboss | - | - | -1 | - | - | xb_hr_expense_employee_advance_request:24 | - |
| Auto Post Entries | `auto_post_entries` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_hr_expense_employee_advance_request:25 | - |
| Allow Multi Request | `allow_multi_request` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_hr_expense_employee_advance_request:28 | - |
| Allow Over Origin Amount | `allow_over_origin_amount` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_hr_expense_employee_advance_request:30 | - |
| Payment Accountants | `payment_accountant_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_hr_expense_employee_advance_request:31 | hotfix_xb_approval_19 |
| Partner | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_hr_expense_employee_advance_request:33 | hotfix_approval_payment_widget |
| Responsible Accountants | `responsible_accountant_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_hr_expense_employee_advance_request:34 | hotfix_approval_accountant |
| Lock Reference Amount | `lock_ref_amount` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_hr_expense_employee_advance_request:36 | - |
| Lock Reference Amount in Nodes | `lock_ref_amount_node_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | workflow.node | xb_hr_expense_employee_advance_request:37 | - |
| Invalid Journal | `invalid_journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | xb_hr_expense_employee_advance_request:40 | - |
| Allow No Payment | `allow_no_payment` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_hr_expense_employee_advance_request:41 | hotfix_xb_approval_42 |
| - | `transfer_partner_mode` | Selection | Tùy chỉnh Xboss | - | - | separate | - | `grouped` = Grouped Entry (Many to One); `separate` = Separate Entries (One to One) | xb_hr_expense_employee_advance_request:42 | hotfix_xb_approval_42 |
| Request Mode | `workflow_mode` | Selection | Tùy chỉnh Xboss | - | - | sequential | - | `sequential` = Sequential; `parallel` = Parallel | xb_hr_expense_employee_advance_request:46 | - |
| Block Settlement Exceeding Advance | `allow_reimbursement_exceeding_advance` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_hr_expense_employee_advance_request:50 | - |
| Document Sign | `document_sign_ids` | One2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_document_sign_ids_custom1` (lưu) | workflow.requirement.document.sign | cc1_approval_report:15 | hotfix_xb_approval_38 |
| Main Attachment | `main_attachment_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | ir.attachment | cc1_approval_report:17 | hotfix_xb_approval_8 |
| Document Sample | `document_sample_id` | Reference | Tùy chỉnh Xboss | - | True | - | compute `_compute_document_sample_id` | `_selection_document_sample` | cc1_approval_report:18 | - |
| Document to Sign | `document_to_sign_id` | Many2one | Tùy chỉnh Xboss | - | True | - | compute `_compute_document_to_sign_id` | workflow.config.requirement.template | cc1_approval_report:21 | - |
| Number of signatures per row | `number_of_signs_per_row` | Selection | Tùy chỉnh Xboss | - | - | three_signs | - | `three_signs` = Three Signs; `four_signs` = Four Signs | cc1_approval_report:22 | - |
| Outstanding Items by Assigned Projects | `outstanding_by_project` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_approval_project:7 | - |
| Outstanding Same Reference | `outstanding_same_reference` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_hr_expense_payment_widget:7 | hotfix_approval_payment_widget_3 |
| Outstanding Same Beneficiary | `outstanding_same_beneficiary` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_hr_expense_payment_widget:8 | hotfix_approval_payment_widget_6 |
| Allow Direct Payable Payment | `allow_direct_payable_payment` | Boolean | Tùy chỉnh Xboss | - | False | False | compute `_compute_allow_direct_payable_payment` (lưu) | - | cc1_approval:7 | hotfix_xb_hr_expense_emp_adv_request_2 |
| Default Journal | `default_journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | cc1_approval:9 | - |
| Expense Has Invoice | `expense_has_invoice` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_expense_has_invoice` (lưu) | - | cc1_approval:10 | - |
| Allow Price Unit is Zero | `allow_zero_price_unit` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_approval:12 | hotfix_xb_approval_34 |
| Allow Retention | `allow_retention` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | cc1_approval:13 | - |
| Retention Journal | `retention_journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | cc1_approval:14 | - |
| Allow Recovery | `allow_recovery` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | cc1_approval:15 | - |
| Recovery Journal | `recovery_journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | cc1_approval:16 | - |
| Is Financial Support ? | `is_financial_support` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | cc1_approval:17 | - |
| Allow Payable Recognition | `allow_payable_recognition` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | cc1_approval:18 | - |
| Partner Recognition | `partner_recognition_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.partner | cc1_approval:19 | - |
| Display Recognition in Draft | `display_recognition_in_draft` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | cc1_approval:21 | hotfix_xb_hr_expense_advance_opening_2 |
| Is Joint Venture Agreement ? | `is_joint_venture_agreement` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | cc1_joint_venture_agreement:7 | - |
| Purchase Journal | `purchase_journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | cc1_joint_venture_agreement:8 | - |
| Bill Taxes | `bill_tax_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.tax | xb_account_approval_invoice_auto_fetch:9 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_workflow |
| `allow_create` | field_default | True | xb_workflow |
| `allow_direct_payable_payment` | field_default | - | hotfix_xb_hr_expense_emp_adv_request_2 |
| `allow_direct_payable_payment` | compute | ['type', 'paid_by', 'type', 'paid_by'] | hotfix_xb_hr_expense_emp_adv_request_2 |
| `allow_multi_request` | field_default | True | xb_hr_expense_employee_advance_request |
| `allow_no_payment` | field_default | - | hotfix_xb_approval_42 |
| `allow_over_origin_amount` | field_default | - | xb_hr_expense_employee_advance_request |
| `allow_payable_recognition` | field_default | - | cc1_approval |
| `allow_recovery` | field_default | - | cc1_approval |
| `allow_reimbursement_exceeding_advance` | field_default | - | xb_hr_expense_employee_advance_request |
| `allow_retention` | field_default | - | cc1_approval |
| `auto_post_entries` | field_default | True | xb_hr_expense_employee_advance_request |
| `automatic` | field_default | - | xb_workflow |
| `display_recognition_in_draft` | field_default | - | hotfix_xb_hr_expense_advance_opening_2 |
| `document_sample_id` | compute | ['model_id'] | cc1_approval_report |
| `document_sign_ids` | compute | ['workflow_id'] | hotfix_xb_approval_38 |
| `document_to_sign_id` | compute | ['requirement_template_ids', 'requirement_template_ids.is_signature'] | cc1_approval_report |
| `domain` | field_default | [] | xb_workflow |
| `expense_has_invoice` | compute | ['type', 'paid_by', 'allow_direct_payable_payment'] | cc1_approval |
| `isActive` | compute | ['workflow_id', 'workflow_id.isActive'] | xb_workflow |
| `is_financial_support` | field_default | - | cc1_approval |
| `is_joint_venture_agreement` | field_default | - | cc1_joint_venture_agreement |
| `lock_ref_amount` | field_default | - | xb_hr_expense_employee_advance_request |
| `minimum_payment_cycle_days` | field_default | -1 | xb_hr_expense_employee_advance_request |
| `model` | related | model_id.model | - |
| `model_id` | onchange | ['type'] | xb_hr_expense_employee_advance_request onchange_type |
| `number_of_signs_per_row` | field_default | three_signs | cc1_approval_report |
| `outstanding_by_project` | field_default | - | xb_approval_project |
| `outstanding_same_beneficiary` | field_default | - | hotfix_approval_payment_widget_6 |
| `outstanding_same_reference` | field_default | True | hotfix_approval_payment_widget_3 |
| `paid_by` | field_default | company_account | xb_hr_expense_employee_advance_request |
| `paid_by` | onchange | ['type'] | xb_hr_expense_employee_advance_request onchange_type |
| `position_page` | field_default | 1 | xb_workflow |
| `related_count` | compute | ['model_id'] | xb_hr_expense_employee_advance_request |
| `requirement_count` | compute | - | xb_workflow |
| `revision_count` | compute | - | xb_workflow |
| `transfer_partner_mode` | field_default | separate | hotfix_xb_approval_42 |
| `type` | field_default | none | xb_hr_expense_employee_advance_request |
| `workflow_mode` | field_default | sequential | xb_hr_expense_employee_advance_request |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `onchange_type` | type | model_id, paid_by | xb_hr_expense_employee_advance_request/models/workflow_config.py:62 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `isActive` | `_compute_isActive` | Có | workflow_id, workflow_id.isActive | xb_workflow/models/workflow_config.py:70 |
| `requirement_count` | `_compute_requirement_count` | Không | - | xb_workflow/models/workflow_config.py:65 |
| `related_count` | `_compute_related_count` | Không | model_id | xb_hr_expense_employee_advance_request/models/workflow_config.py:54 |
| `revision_count` | `_compute_revision_count` | Không | - | xb_workflow/models/workflow_config.py:57 |
| `document_sign_ids` | `_compute_document_sign_ids_custom1` | Có | workflow_id | hotfix_xb_approval_38/models/workflow_config.py:11 |
| `document_sample_id` | `_compute_document_sample_id` | Không | model_id | cc1_approval_report/models/workflow_config.py:34 |
| `document_to_sign_id` | `_compute_document_to_sign_id` | Không | requirement_template_ids, requirement_template_ids.is_signature | cc1_approval_report/models/workflow_config.py:28 |
| `allow_direct_payable_payment` | `_compute_allow_direct_payable_payment` | Có | type, paid_by, type, paid_by | hotfix_xb_hr_expense_emp_adv_request_2/model/workflow_config.py:11 |
| `expense_has_invoice` | `_compute_expense_has_invoice` | Có | type, paid_by, allow_direct_payable_payment | cc1_approval/models/workflow_config.py:30 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_bill_tax_ids` | bill_tax_ids | Bill taxes %(first)s and %(second)s have the same rate for company %(company)s; keep only one so Get Bills knows which to use. | xb_account_approval_invoice_auto_fetch/models/workflow_config.py:26 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Revision | `action_create_revision` | object | child_ids | - | - | xb_workflow |
| - | `action_open_workflow` | object | - | - | - | xb_workflow |
| - | `action_apply_workflow` | object | not model_id or workflow_id == False or isActive == True | - | - | xb_workflow |
| - | `action_cancel_workflow` | object | not model_id or workflow_id == False or isActive == False | - | - | xb_workflow |
| - | `action_open_workflow_revision` | object | revision_count == 0 | - | - | xb_workflow |
| - | `action_open_workflow_requirement` | object | - | - | - | xb_workflow |
| - | `action_open_related_data` | object | - | - | - | xb_workflow |
| - | `create_related_data` | object | not allow_create | - | - | xb_workflow |
| Preview Document | `action_preview_document` | object | - | - | - | cc1_approval_report |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_allow_direct_payable_payment`
Decorator: `api.depends('type', 'paid_by')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/workflow_config.py:24 | Không | - | allow_direct_payable_payment | - | - | - | - | - |
| 2 | hotfix_xb_hr_expense_emp_adv_request_2 | Tùy chỉnh Xboss | model/workflow_config.py:11 | Không | - | allow_direct_payable_payment | - | - | - | - | - |

### `_compute_related_count`
Decorator: `api.depends('model_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow | Tùy chỉnh Xboss | models/workflow_config.py:61 | Không | - | related_count | - | - | - | - | - |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/workflow_config.py:54 | Có | 1/1 | related_count | - | - | 2 | - | gọi get_workflow_field_name |

### `_get_apply_workflow_from_config`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow | Tùy chỉnh Xboss | models/workflow_config.py:500 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_approval_12 | Tùy chỉnh Xboss | models/workflow_config.py:11 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `action_open_related_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow | Tùy chỉnh Xboss | models/workflow_config.py:422 | Không | - | - | - | - | - | No action found for this model | - |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/workflow_config.py:88 | Có | 3/0 | default_x_workflow_id | - | - | 1 | - | - |

### `get_requirement_document_view_arch`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow | Tùy chỉnh Xboss | models/workflow_config.py:186 | Không | - | - | - | - | 1 | - | - |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/workflow_config.py:107 | Có | 0/5 | - | - | - | - | - | - |

### `onchange_type`
Decorator: `api.onchange('type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow | Tùy chỉnh Xboss | models/workflow_config.py:75 | Không | - | model_id | - | - | - | - | - |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/workflow_config.py:62 | Có | 1/0 | model_id, paid_by | - | - | - | - | ref hr_expense.model_hr_expense_sheet,xb_hr_employee_advance.model_employee_advance |

### `_apply_workflow_requirement_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow | Tùy chỉnh Xboss | models/workflow_config.py:397 | Không | - | - | - | - | - | - | gọi make_apply_workflow_fields,make_apply_workflow_views |

### `_check_bill_tax_ids`
Decorator: `api.constrains('bill_tax_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_invoice_auto_fetch | Tùy chỉnh Xboss | models/workflow_config.py:26 | Không | - | - | - | - | - | Bill taxes %(first)s and %(second)s have the same rate for company %(company)s; keep only one so Get Bills knows which to use. | gọi _get_bill_tax_key |

### `_compute_document_sample_id`
Decorator: `api.depends('model_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval_report | Tùy chỉnh Xboss | models/workflow_config.py:34 | Không | - | document_sample_id | - | - | - | - | - |

### `_compute_document_sign_ids`
Decorator: `api.depends('workflow_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval_report | Tùy chỉnh Xboss | models/workflow_config.py:44 | Không | - | document_sign_ids | - | - | - | - | - |

### `_compute_document_sign_ids_custom1`
Decorator: `api.depends('workflow_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_xb_approval_38 | Tùy chỉnh Xboss | models/workflow_config.py:11 | Không | - | document_sign_ids | - | - | - | - | - |

### `_compute_document_to_sign_id`
Decorator: `api.depends('requirement_template_ids', 'requirement_template_ids.is_signature')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval_report | Tùy chỉnh Xboss | models/workflow_config.py:28 | Không | - | document_to_sign_id | - | - | - | - | - |

### `_compute_expense_has_invoice`
Decorator: `api.depends('type', 'paid_by', 'allow_direct_payable_payment')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/workflow_config.py:30 | Không | - | expense_has_invoice | - | - | - | - | - |

### `_compute_isActive`
Decorator: `api.depends('workflow_id', 'workflow_id.isActive')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow | Tùy chỉnh Xboss | models/workflow_config.py:70 | Không | - | isActive | - | - | - | - | - |

### `_compute_requirement_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow | Tùy chỉnh Xboss | models/workflow_config.py:65 | Không | - | requirement_count | - | - | - | - | - |

### `_compute_revision_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow | Tùy chỉnh Xboss | models/workflow_config.py:57 | Không | - | revision_count | - | - | - | - | - |

### `_dashboard_approval_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_dashboard | Tùy chỉnh Xboss | models/workflow_config.py:42 | Không | - | - | - | - | 1 | - | - |

### `_get_bill_tax_key`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_invoice_auto_fetch | Tùy chỉnh Xboss | models/workflow_config.py:17 | Không | - | - | - | - | - | - | - |

### `_get_bill_tax_map`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_invoice_auto_fetch | Tùy chỉnh Xboss | models/workflow_config.py:38 | Không | - | - | - | - | 1 | - | gọi _get_bill_tax_key |

### `_get_dashboard_subordinate_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_dashboard | Tùy chỉnh Xboss | models/workflow_config.py:252 | Không | - | subordinate_id.id | - | 1 | - | - | gọi _get_dashboard_workflow_data |

### `_get_dashboard_workflow_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_dashboard | Tùy chỉnh Xboss | models/workflow_config.py:183 | Không | - | - | - | - | 1 | - | gọi _dashboard_approval_domain |

### `_prepare_workflow_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow | Tùy chỉnh Xboss | models/workflow_config.py:79 | Không | - | - | - | - | - | No view found for model %s | - |

### `_selection_document_sample`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval_report | Tùy chỉnh Xboss | models/workflow_config.py:12 | Không | - | - | - | - | 1 | - | - |

### `_trigger_workflow_initial_setup`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow | Tùy chỉnh Xboss | models/workflow_config.py:515 | Không | - | x_workflow_config_id | - | - | - | - | gọi write |

### `action_apply_workflow`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow | Tùy chỉnh Xboss | models/workflow_config.py:402 | Không | - | - | - | - | - | No workflow found | - |

### `action_cancel_workflow`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow | Tùy chỉnh Xboss | models/workflow_config.py:408 | Không | - | - | - | - | - | No workflow found | - |

### `action_create_revision`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow | Tùy chỉnh Xboss | models/workflow_config.py:437 | Không | - | allow_create | tạo workflow.config | - | - | - | gọi write |

### `action_open_workflow`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow | Tùy chỉnh Xboss | models/workflow_config.py:95 | Không | - | workflow_id | tạo workflow.base | - | - | - | ref just_workflow_engine.view_workflow_base_diagram; mở workflow.base; gọi _prepare_workflow_data |

### `action_open_workflow_requirement`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow | Tùy chỉnh Xboss | models/workflow_config.py:414 | Không | - | - | - | - | - | - | - |

### `action_open_workflow_revision`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow | Tùy chỉnh Xboss | models/workflow_config.py:460 | Không | - | - | - | - | - | - | - |

### `action_preview_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval_report | Tùy chỉnh Xboss | models/workflow_config.py:54 | Không | - | main_attachment_id, is_sample_document, mimetype, raw | tạo ir.attachment | - | - | No document sample found. Please create a document sample first. Or you do not have the permission to view data from the selected model. Please check if you have been granted the necessary access righ | - |

### `create_related_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow | Tùy chỉnh Xboss | models/workflow_config.py:425 | Không | - | - | - | - | - | - | gọi action_open_related_data,get_workflow_field_name |

### `dashboard_open_request_action`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_dashboard | Tùy chỉnh Xboss | models/workflow_config.py:31 | Không | - | force_user_id | - | - | - | - | gọi _dashboard_approval_domain |

### `get_custom_fields_requirement_document_form_view_arch`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow | Tùy chỉnh Xboss | models/workflow_config.py:302 | Không | - | - | - | - | - | - | - |

### `get_dashboard_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_dashboard | Tùy chỉnh Xboss | models/workflow_config.py:12 | Không | - | - | - | - | - | - | gọi _get_dashboard_subordinate_data,_get_dashboard_workflow_data |

### `get_workflow_field_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow | Tùy chỉnh Xboss | models/workflow_config.py:112 | Không | - | - | - | - | - | - | - |

### `make_apply_workflow_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow | Tùy chỉnh Xboss | models/workflow_config.py:115 | Không | - | - | tạo ir.model.fields; tạo ir.model.fields; tạo ir.model.fields | - | 4 | - | gọi get_workflow_field_name,make_automatic_field |

### `make_apply_workflow_views`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow | Tùy chỉnh Xboss | models/workflow_config.py:346 | Không | - | arch | tạo ir.ui.view | - | 4 | - | gọi get_custom_fields_requirement_document_form_view_arch,get_requirement_document_view_arch,get_workflow_field_name |

### `make_automatic_field`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow | Tùy chỉnh Xboss | models/workflow_config.py:467 | Không | - | field_wf_id | tạo ? | - | - | - | gọi write |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/workflow_config.py:72 | Có | 2/2 | - | - | - | 1 | You cannot change the workflow mode to sequential because there are multiple expense sheets associated with this workflow. | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_workflow_overview | Overview | kanban | [('automatic', '=', False)] | {'search_default_grp_category': 1} | xb_workflow |
| action_workflow_config | Workflow Config | tree,form | - | - | xb_workflow |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_workflow_config | Workflow Config | menu_workflow_root | - | xb_workflow |
| menu_approval_workflow_config | Workflow Config | menu_approval_workflow_root | - | xb_workflow |
| menu_workflow_overview | Overview | xb_workflow.xb_approval_root | - | xb_workflow |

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
| workflow_config_record_rule | Workflow Config: groups access | ['&', '\|', ('groups_id', '=', False), ('groups_id', 'in', user.groups_id.ids), '\|',  ('user_ids', '=', False), ('user_ids', 'in', [user.id])] | - | - | xb_workflow |
| workflow_config_record_rule_company | Workflow Config: companies access | ['\|', ('company_ids', '=', False), ('company_ids', 'in', company_ids)] | - | - | xb_workflow |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `xb_workflow.group_workflow_manager` | RWCD | xb_workflow |
| `base.group_user` | R--- | xb_workflow |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `xb_workflow_approval.group_workflow_manager` | Workflow Manager | - |
| `project.base.group_user` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `xb_workflow.group_workflow_manager` | Workflow Manager | - |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `sale_timesheet.base.group_user` | - | uom.group_uom |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | hotfix_xb_approval_12/models/workflow_config.py:11 _get_apply_workflow_from_config | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | xb_approval_dashboard/models/workflow_config.py:252 _get_dashboard_subordinate_data | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| sudo | Trung bình | xb_hr_expense_employee_advance_request/models/workflow_config.py:54 _compute_related_count | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_hr_expense_employee_advance_request/models/workflow_config.py:62 onchange_type | Tham chiếu cứng: hr_expense.model_hr_expense_sheet, xb_hr_employee_advance.model_employee_advance |
| env_ref | Trung bình | xb_workflow/models/workflow_config.py:95 action_open_workflow | Tham chiếu cứng: just_workflow_engine.view_workflow_base_diagram |
| sudo | Trung bình | xb_workflow/models/workflow_config.py:115 make_apply_workflow_fields | Chạy quyền hệ thống (4 chỗ) |
| sudo | Trung bình | xb_workflow/models/workflow_config.py:186 get_requirement_document_view_arch | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_workflow/models/workflow_config.py:346 make_apply_workflow_views | Chạy quyền hệ thống (4 chỗ) |
| sudo | Trung bình | xb_hr_expense_employee_advance_request/models/workflow_config.py:88 action_open_related_data | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_expense_employee_advance_request/models/workflow_config.py:72 write | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_approval_report/models/workflow_config.py:12 _selection_document_sample | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_dashboard/models/workflow_config.py:42 _dashboard_approval_domain | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_dashboard/models/workflow_config.py:183 _get_dashboard_workflow_data | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_approval_invoice_auto_fetch/models/workflow_config.py:38 _get_bill_tax_map | Chạy quyền hệ thống (1 chỗ) |
| sensitive_button_no_group | Trung bình | xb_workflow/views/workflow_config_views.xml workflow_config_form | Nút action_cancel_workflow (action_cancel_workflow) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | xb_workflow/models/workflow_config.py:17 | Trường active không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_workflow/models/workflow_config.py:38 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_workflow/models/workflow_config.py:49 | Trường field_wf_id không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_approval_report/models/workflow_config.py:17 | Trường main_attachment_id không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_joint_venture_agreement/models/workflow_config.py:8 | Trường purchase_journal_id không có trên view nào đã quét |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: oris_hub

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### action_open_related_data

- Điểm vào: action_open_related_data (hàm action_open_related_data)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_workflow (models/workflow_config.py:422), Tùy chỉnh Xboss, không gọi super
  2. xb_hr_expense_employee_advance_request (models/workflow_config.py:88), Tùy chỉnh Xboss, gọi super
- Báo lỗi: No action found for this model
- Chạy quyền hệ thống (sudo) ở: xb_hr_expense_employee_advance_request:88
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Preview Document

- Điểm vào: Preview Document (hàm action_preview_document)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. cc1_approval_report (models/workflow_config.py:54), Tùy chỉnh Xboss, không gọi super
- Trường được gán: main_attachment_id
- Tạo bản ghi: ir.attachment
- Báo lỗi: No document sample found. Please create a document sample first. Or you do not have the permission to view data from the selected model. Please check if you have been granted the necessary access rights.; Model don't support sample document.; No report found. Please select a report first.
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_open_workflow

- Điểm vào: action_open_workflow (hàm action_open_workflow)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_workflow (models/workflow_config.py:95), Tùy chỉnh Xboss, không gọi super
- Trường được gán: workflow_id
- Tạo bản ghi: workflow.base
- Hàm phụ được gọi: _prepare_workflow_data
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Revision

- Điểm vào: Revision (hàm action_create_revision)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_workflow (models/workflow_config.py:437), Tùy chỉnh Xboss, không gọi super
- Tạo bản ghi: workflow.config
- Hàm phụ được gọi: write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_cancel_workflow

- Điểm vào: action_cancel_workflow (hàm action_cancel_workflow)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_workflow (models/workflow_config.py:408), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: No workflow found
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_apply_workflow

- Điểm vào: action_apply_workflow (hàm action_apply_workflow)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_workflow (models/workflow_config.py:402), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: No workflow found
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### create_related_data

- Điểm vào: create_related_data (hàm create_related_data)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_workflow (models/workflow_config.py:425), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: action_open_related_data; get_workflow_field_name
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_open_workflow_revision

- Điểm vào: action_open_workflow_revision (hàm action_open_workflow_revision)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_workflow (models/workflow_config.py:460), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
