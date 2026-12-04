# Hồ sơ kỹ thuật: `oi_risk_management.risk`

Mô tả: Risks  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`, `risk.approval.record.mixin`  
Thuộc tính: _description=Risks

## Số liệu

- Trường: 35 (Xboss 35, chuẩn bị sửa 0)
- Hàm: 23 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 6 (Xboss 6); báo cáo 0; cron 0; record rule 3
- Phát hiện: {'Cao': 0, 'Trung bình': 4, 'Thấp': 6, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| oi_risk_management | Tùy chỉnh Xboss | define | models/risk.py:18 |
| xb_risk_management | Tùy chỉnh Xboss | extend | models/risk.py:7 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `snapshot_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | oi_risk_management.risk | oi_risk_management:67 | - |
| - | `snapshots_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_snapshots_count` | - | oi_risk_management:68 | - |
| - | `original_risk_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | oi_risk_management.risk | oi_risk_management:69 | - |
| - | `version` | Char | Tùy chỉnh Xboss | - | True | 1.0 | - | - | oi_risk_management:72 | - |
| - | `version_date` | Datetime | Tùy chỉnh Xboss | - | True | fields.Datetime.now | - | - | oi_risk_management:73 | - |
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | oi_risk_management:80 | - |
| - | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | oi_risk_management:81 | - |
| - | `description` | Text | Tùy chỉnh Xboss | - | - | - | compute `_compute_description` | - | oi_risk_management:82 | - |
| - | `main_cause` | Text | Tùy chỉnh Xboss | - | - | - | - | - | oi_risk_management:83 | - |
| - | `owner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.job | oi_risk_management:84 | - |
| - | `owner_employee_ids` | One2many | Tùy chỉnh Xboss | - | - | - | related `owner_id.employee_ids` | hr.employee | oi_risk_management:85 | - |
| - | `target_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | oi_risk_management:86 | - |
| - | `uncertainty` | Text | Tùy chỉnh Xboss | - | - | - | - | - | oi_risk_management:94 | - |
| - | `consequences` | Text | Tùy chỉnh Xboss | - | - | - | - | - | oi_risk_management:95 | - |
| - | `is_board` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | oi_risk_management:97 | - |
| - | `tag_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | oi_risk_management.activity_tag | oi_risk_management:101 | - |
| - | `category_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | oi_risk_management.activity_category | oi_risk_management:102 | - |
| - | `department_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.department | oi_risk_management:104 | - |
| - | `risk_analysis_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | oi_risk_management.risk_analysis_line | oi_risk_management:107 | - |
| - | `risk_evaluation_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | oi_risk_management.risk_evaluation_line | oi_risk_management:108 | - |
| - | `severity_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_severity_line_id` (lưu) | oi_risk_management.risk_evaluation_line | oi_risk_management:112 | - |
| - | `likelihood_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_likelihood_line_id` (lưu) | oi_risk_management.risk_evaluation_line | oi_risk_management:114 | - |
| - | `control_effectiveness_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | oi_risk_management.risk_criteria | oi_risk_management:116 | - |
| - | `control_effectiveness_risk_criteria_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_control_effectiveness_risk_criteria_ids` | oi_risk_management.risk_criteria | oi_risk_management:118 | - |
| - | `inherent_risk_total_score` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_inherent_risk_total_score` (lưu) | `RISK_SCORES` | oi_risk_management:124 | - |
| - | `current_risk_total_score` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_current_risk_total_score` (lưu) | `RISK_SCORES` | oi_risk_management:126 | - |
| - | `residual_risk_total_score` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_residual_risk_total_score` (lưu) | `RISK_SCORES` | oi_risk_management:128 | - |
| - | `main_risk_total_score` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_main_risk_total_score` (lưu) | `RISK_SCORES` | oi_risk_management:130 | - |
| - | `is_assessment_complete` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_assessment_complete` | - | oi_risk_management:132 | - |
| Report Files | `attachment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | ir.attachment | xb_risk_management:10 | - |
| - | `date_from` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_risk_management:18 | - |
| - | `date_to` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_risk_management:19 | - |
| - | `extension_of_completion_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_risk_management:20 | - |
| Responsible | `responsible_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.employee | xb_risk_management:22 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | oi_risk_management |
| `control_effectiveness_risk_criteria_ids` | compute | - | oi_risk_management |
| `current_risk_total_score` | compute | ['risk_evaluation_line_ids.current_risk'] | oi_risk_management |
| `description` | compute | ['name', 'main_cause', 'consequences'] | oi_risk_management |
| `inherent_risk_total_score` | compute | ['risk_evaluation_line_ids.inherent_risk'] | oi_risk_management |
| `is_assessment_complete` | compute | ['severity_line_id.inherent_risk', 'severity_line_id.current_risk', 'severity_line_id.residual_risk', 'likelihood_line_id.inherent_risk', 'likelihood_line_id.current_risk', 'likelihood_line_id.residua | oi_risk_management |
| `is_board` | field_default | - | oi_risk_management |
| `likelihood_line_id` | compute | ['risk_evaluation_line_ids'] | oi_risk_management |
| `main_risk_total_score` | compute | ['risk_evaluation_line_ids.inherent_risk', 'risk_evaluation_line_ids.current_risk', 'risk_evaluation_line_ids.residual_risk'] | oi_risk_management |
| `owner_employee_ids` | related | owner_id.employee_ids | - |
| `owner_id` | onchange | ['department_id'] | oi_risk_management _onchange_department_id |
| `owner_id` | onchange | ['responsible_id'] | xb_risk_management _onchange_responsible_id |
| `residual_risk_total_score` | compute | ['risk_evaluation_line_ids.residual_risk'] | oi_risk_management |
| `responsible_id` | onchange | ['department_id'] | xb_risk_management _onchange_responsible_department_id |
| `risk_evaluation_line_ids` | default_get | - | oi_risk_management |
| `severity_line_id` | compute | ['risk_evaluation_line_ids'] | oi_risk_management |
| `snapshots_count` | compute | ['snapshot_ids'] | oi_risk_management |
| `version` | field_default | 1.0 | oi_risk_management |
| `version_date` | field_default | fields.Datetime.now | oi_risk_management |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_department_id` | department_id | owner_id | oi_risk_management/models/risk.py:135 |
| `_onchange_responsible_id` | responsible_id | owner_id | xb_risk_management/models/risk.py:34 |
| `_onchange_responsible_department_id` | department_id | responsible_id | xb_risk_management/models/risk.py:39 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `snapshots_count` | `_compute_snapshots_count` | Không | snapshot_ids | oi_risk_management/models/risk.py:76 |
| `description` | `_compute_description` | Không | name, main_cause, consequences | oi_risk_management/models/risk.py:89 |
| `severity_line_id` | `_compute_severity_line_id` | Có | risk_evaluation_line_ids | oi_risk_management/models/risk.py:173 |
| `likelihood_line_id` | `_compute_likelihood_line_id` | Có | risk_evaluation_line_ids | oi_risk_management/models/risk.py:178 |
| `control_effectiveness_risk_criteria_ids` | `_compute_control_effectiveness_risk_criteria_ids` | Không | - | oi_risk_management/models/risk.py:141 |
| `inherent_risk_total_score` | `_compute_inherent_risk_total_score` | Có | risk_evaluation_line_ids.inherent_risk | oi_risk_management/models/risk.py:200 |
| `current_risk_total_score` | `_compute_current_risk_total_score` | Có | risk_evaluation_line_ids.current_risk | oi_risk_management/models/risk.py:204 |
| `residual_risk_total_score` | `_compute_residual_risk_total_score` | Có | risk_evaluation_line_ids.residual_risk | oi_risk_management/models/risk.py:208 |
| `main_risk_total_score` | `_compute_main_risk_total_score` | Có | risk_evaluation_line_ids.inherent_risk, risk_evaluation_line_ids.current_risk, risk_evaluation_line_ids.residual_risk | oi_risk_management/models/risk.py:213 |
| `is_assessment_complete` | `_compute_is_assessment_complete` | Không | severity_line_id.inherent_risk, severity_line_id.current_risk, severity_line_id.residual_risk, likelihood_line_id.inherent_risk, likelihood_line_id.current_risk, likelihood_line_id.residual_risk, cont | oi_risk_management/models/risk.py:151 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Submit | `action_submit` | object | state not in ['draft'] | - | - | oi_risk_management |
| Approve | `action_approve` | object | state not in ['submitted'] | oi_risk_management.group_risk_manager | - | oi_risk_management |
| Reject | `action_reject` | object | state not in ['submitted'] | oi_risk_management.group_risk_manager | - | oi_risk_management |
| Reset to draft | `action_draft` | object | state not in ['approved', 'rejected', 'submitted'] | oi_risk_management.group_risk_manager | Reset to draft ? | oi_risk_management |
| - | `action_open_versions` | object | original_risk_id != False | - | - | oi_risk_management |
| Change Status | `action_change_status` | object | - | - | - | oi_risk_management |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_after_approval_states`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | oi_risk_management | Tùy chỉnh Xboss | models/risk.py:62 | Không | - | - | - | - | - | - | - |

### `_before_approval_states`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | oi_risk_management | Tùy chỉnh Xboss | models/risk.py:24 | Không | - | - | - | - | - | - | - |

### `_compute_control_effectiveness_risk_criteria_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | oi_risk_management | Tùy chỉnh Xboss | models/risk.py:141 | Không | - | control_effectiveness_risk_criteria_ids | - | - | - | - | - |

### `_compute_current_risk_total_score`
Decorator: `api.depends('risk_evaluation_line_ids.current_risk')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | oi_risk_management | Tùy chỉnh Xboss | models/risk.py:204 | Không | - | - | - | - | - | - | gọi _compute_risk_total_score |

### `_compute_description`
Decorator: `api.depends('name', 'main_cause', 'consequences')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | oi_risk_management | Tùy chỉnh Xboss | models/risk.py:89 | Không | - | description | - | - | - | - | - |

### `_compute_inherent_risk_total_score`
Decorator: `api.depends('risk_evaluation_line_ids.inherent_risk')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | oi_risk_management | Tùy chỉnh Xboss | models/risk.py:200 | Không | - | - | - | - | - | - | gọi _compute_risk_total_score |

### `_compute_is_assessment_complete`
Decorator: `api.depends('severity_line_id.inherent_risk', 'severity_line_id.current_risk', 'severity_line_id.residual_risk', 'likelihood_line_id.inherent_risk', 'likelihood_line_id.current_risk', 'likelihood_line_id.residual_risk', 'control_effectiveness_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | oi_risk_management | Tùy chỉnh Xboss | models/risk.py:151 | Không | - | is_assessment_complete | - | - | - | - | - |

### `_compute_likelihood_line_id`
Decorator: `api.depends('risk_evaluation_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | oi_risk_management | Tùy chỉnh Xboss | models/risk.py:178 | Không | - | likelihood_line_id | - | - | - | - | - |

### `_compute_main_risk_total_score`
Decorator: `api.depends('risk_evaluation_line_ids.inherent_risk', 'risk_evaluation_line_ids.current_risk', 'risk_evaluation_line_ids.residual_risk')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | oi_risk_management | Tùy chỉnh Xboss | models/risk.py:213 | Không | - | main_risk_total_score | - | - | 1 | - | - |

### `_compute_residual_risk_total_score`
Decorator: `api.depends('risk_evaluation_line_ids.residual_risk')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | oi_risk_management | Tùy chỉnh Xboss | models/risk.py:208 | Không | - | - | - | - | - | - | gọi _compute_risk_total_score |

### `_compute_risk_total_score`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | oi_risk_management | Tùy chỉnh Xboss | models/risk.py:182 | Không | - | - | - | - | - | - | - |

### `_compute_severity_line_id`
Decorator: `api.depends('risk_evaluation_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | oi_risk_management | Tùy chỉnh Xboss | models/risk.py:173 | Không | - | severity_line_id | - | - | - | - | - |

### `_compute_snapshots_count`
Decorator: `api.depends('snapshot_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | oi_risk_management | Tùy chỉnh Xboss | models/risk.py:76 | Không | - | snapshots_count | - | - | - | - | - |

### `_on_submit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | oi_risk_management | Tùy chỉnh Xboss | models/risk.py:27 | Không | - | - | - | - | - | - | - |

### `_onchange_department_id`
Decorator: `api.onchange('department_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | oi_risk_management | Tùy chỉnh Xboss | models/risk.py:135 | Không | - | owner_id | - | - | - | - | - |

### `_onchange_responsible_department_id`
Decorator: `api.onchange('department_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_risk_management | Tùy chỉnh Xboss | models/risk.py:39 | Không | - | responsible_id | - | - | - | - | - |

### `_onchange_responsible_id`
Decorator: `api.onchange('responsible_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_risk_management | Tùy chỉnh Xboss | models/risk.py:34 | Không | - | owner_id | - | - | - | - | - |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | oi_risk_management | Tùy chỉnh Xboss | models/risk.py:42 | Không | - | - | - | - | - | - | gọi create_snapshot |

### `action_open_risk_form`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | oi_risk_management | Tùy chỉnh Xboss | models/risk.py:233 | Không | - | - | - | - | - | - | ref oi_risk_management.risk_form; mở oi_risk_management.risk |

### `action_open_versions`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | oi_risk_management | Tùy chỉnh Xboss | models/risk.py:243 | Không | - | active_test, button_edit_enabled, context, display_name, domain | - | - | - | - | ref oi_risk_management.list_of_risks_action |

### `action_submit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_risk_management | Tùy chỉnh Xboss | models/risk.py:25 | Có | 3/0 | - | - | - | - | - | - |

### `create_snapshot`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | oi_risk_management | Tùy chỉnh Xboss | models/risk.py:46 | Không | - | version, version_date | - | - | 1 | - | - |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | oi_risk_management | Tùy chỉnh Xboss | models/risk.py:219 | Có | 0/3 | risk_evaluation_line_ids | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| oi_risk_management.list_of_risks_action | List of Risks | tree,form,graph,pivot,activity | - | - | oi_risk_management |
| oi_risk_management.risks_view | List of Risks | tree,form,graph,pivot,activity | - | {             'search_default_risk': 1,         } | oi_risk_management |
| oi_risk_management.list_of_risks_board_approval_action | List of Risks Board Approval | tree | [('main_risk_total_score', 'in', ['high', 'very_high']),                               ('state', 'in', ['approved'])] | - | oi_risk_management |
| oi_risk_management.list_of_risks_board_action | Board List of Risks | tree,form,graph,pivot,activity | [('is_board', '=', True)] | - | oi_risk_management |
| oi_risk_management.list_of_risks_exco_action | Exco List of Risks | tree,form,graph,pivot,activity | [('main_risk_total_score', 'in', ['high', 'very_high'])] | {             'search_default_department': 1,         } | oi_risk_management |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| oi_risk_management.risk_tree_menu | Risks | oi_risk_management.menu_root | oi_risk_management.group_risk_user | oi_risk_management |
| oi_risk_management.list_of_risks_board_approval_menu | Board Approval | oi_risk_management.list_of_risks_activity_menu | - | oi_risk_management |
| oi_risk_management.list_of_risks_all_menu | All | oi_risk_management.list_of_risks_activity_menu | - | oi_risk_management |
| oi_risk_management.list_of_risks_board_menu | Board | oi_risk_management.list_of_risks_activity_menu | oi_risk_management.group_risk_ceo | oi_risk_management |
| oi_risk_management.list_of_risks_exco_menu | Exco | oi_risk_management.list_of_risks_activity_menu | - | oi_risk_management |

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
| rule_risk_user_own_records | Risk: User sees only own records (by responsible_id) | [('responsible_id.user_id', '=', user.id)] | ['oi_risk_management.group_risk_user'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'True'} | xb_risk_management |
| rule_risk_department_records | Risk: User sees own department | ['\|', ('department_id', '=', False), ('department_id.member_ids.user_id', '=', user.id)] | ['base.group_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | xb_risk_management |
| rule_risk_manager_all_records | Risk: Manager sees all records | [(1, '=', 1)] | ['oi_risk_management.group_risk_manager'] | {'read': 'True', 'write': 'True', 'create': 'True', 'unlink': 'True'} | xb_risk_management |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `oi_risk_management.group_risk_manager` | RWCD | oi_risk_management |
| `oi_risk_management.group_risk_user` | RW-- | oi_risk_management |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `oi_risk_management.oi_risk_management.group_risk_user` | User | base.group_user |
| `oi_risk_management.oi_risk_management.group_risk_manager` | Manager | oi_risk_management.group_risk_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | oi_risk_management/models/risk.py:46 create_snapshot | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | oi_risk_management/models/risk.py:213 _compute_main_risk_total_score | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | oi_risk_management/models/risk.py:233 action_open_risk_form | Tham chiếu cứng: oi_risk_management.risk_form |
| env_ref | Trung bình | oi_risk_management/models/risk.py:243 action_open_versions | Tham chiếu cứng: oi_risk_management.list_of_risks_action |
| field_not_on_view | Thấp | oi_risk_management/models/risk.py:67 | Trường snapshot_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | oi_risk_management/models/risk.py:80 | Trường active không có trên view nào đã quét |
| field_not_on_view | Thấp | oi_risk_management/models/risk.py:85 | Trường owner_employee_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | oi_risk_management/models/risk.py:112 | Trường severity_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | oi_risk_management/models/risk.py:114 | Trường likelihood_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | oi_risk_management/models/risk.py:132 | Trường is_assessment_complete không có trên view nào đã quét |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Submit

- Điểm vào: Submit (hàm action_submit)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_risk_management (models/risk.py:25), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_open_versions

- Điểm vào: action_open_versions (hàm action_open_versions)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. oi_risk_management (models/risk.py:243), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Reset to draft

- Điểm vào: Reset to draft (hàm action_draft)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. oi_risk_management (models/risk.py:42), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: create_snapshot
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
