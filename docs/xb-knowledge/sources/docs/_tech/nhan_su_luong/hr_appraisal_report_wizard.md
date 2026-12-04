# Hồ sơ kỹ thuật: `hr.appraisal.report.wizard`

Mô tả: HR Appraisal Report Wizard  
Loại: transient  
Thuộc tính: _description=HR Appraisal Report Wizard

## Số liệu

- Trường: 5 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 4 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| cc1_pa | Tùy chỉnh Xboss | define | wizard/hr_appraisal_report_wizard.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Report | `report_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | ir.actions.report | cc1_pa:18 | - |
| Appraisals | `appraisal_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_appraisal_ids` | hr.appraisal | cc1_pa:19 | - |
| Date Start | `date_start` | Date | Tùy chỉnh Xboss | - | - | lambda self: self._default_date_start() | - | - | cc1_pa:20 | - |
| Date End | `date_end` | Date | Tùy chỉnh Xboss | - | - | lambda self: self._default_date_end() | - | - | cc1_pa:21 | - |
| Sort By | `sort_by` | Selection | Tùy chỉnh Xboss | - | - | department_id | - | `department_id` = Department; `state` = State | cc1_pa:22 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `appraisal_ids` | compute | - | cc1_pa |
| `date_end` | field_default | lambda self: self._default_date_end() | cc1_pa |
| `date_start` | field_default | lambda self: self._default_date_start() | cc1_pa |
| `report_id` | action_context | ref('cc1_pa.action_report_print_pa_progress_report') | cc1_pa action_print_pa_progress_report |
| `report_id` | action_context | ref('cc1_pa.action_report_print_pa_result_summary') | cc1_pa action_print_pa_result_summary |
| `sort_by` | field_default | department_id | cc1_pa |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `appraisal_ids` | `_compute_appraisal_ids` | Không | - | cc1_pa/wizard/hr_appraisal_report_wizard.py:27 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Print | `action_print_report` | object | - | - | - | cc1_pa |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_appraisal_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | wizard/hr_appraisal_report_wizard.py:27 | Không | - | appraisal_ids | - | - | - | - | - |

### `_default_date_end`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | wizard/hr_appraisal_report_wizard.py:14 | Không | - | - | - | - | - | - | - |

### `_default_date_start`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | wizard/hr_appraisal_report_wizard.py:10 | Không | - | - | - | - | - | - | - |

### `action_print_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | wizard/hr_appraisal_report_wizard.py:36 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_print_pa_progress_report | PA Progress Report | form | - | {'not_selected_report': True, 'default_report_id': ref('cc1_pa.action_report_print_pa_progress_report')} | cc1_pa |
| action_print_pa_result_summary | PA Result Summary | form | - | {'not_selected_report': True, 'default_report_id': ref('cc1_pa.action_report_print_pa_result_summary')} | cc1_pa |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_pa_progress_report | PA Progress Report | xb_hr_appraisal.menu_hr_appraisal_report | xb_hr_appraisal.group_hr_appraisal_manager | cc1_pa |
| menu_pa_result_summary | PA Result Summary | xb_hr_appraisal.menu_hr_appraisal_report | xb_hr_appraisal.group_hr_appraisal_manager | cc1_pa |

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
| `xb_hr_appraisal.group_hr_appraisal_manager` | RWC- | cc1_pa |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_hr_appraisal.xb_hr_appraisal.group_hr_appraisal_manager` | Administrator | xb_hr_appraisal.group_hr_appraisal_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | cc1_pa/wizard/hr_appraisal_report_wizard.py:19 | Trường appraisal_ids không có trên view nào đã quét |
