# Hồ sơ kỹ thuật: `report.template.config`

Mô tả: Report Template Config  
Loại: model  
Thuộc tính: _description=Report Template Config, _rec_name=name

## Số liệu

- Trường: 18 (Xboss 18, chuẩn bị sửa 0)
- Hàm: 6 (ghi đè hàm chuẩn 0, ghi đè không gọi super 1)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 2, 'Trung bình': 0, 'Thấp': 2, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_report | Tùy chỉnh Xboss | define | models/report_template_config.py:7 |
| xb_qweb_templates | Tùy chỉnh Xboss | extend | models/report_config.py:4 |
| xb_report_sign | Tùy chỉnh Xboss | extend | models/report_template_config.py:3 |
| xb_sign_rule | Tùy chỉnh Xboss | extend | models/report_template_config.py:3 |
| cc1_hcm_recruitment | Tùy chỉnh Xboss | extend | models/report_template_config.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Template | `template` | Many2one | Tùy chỉnh Xboss | - | - | - | - | ir.attachment | xb_report:13 | - |
| Template File | `file` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | xb_report:14 | - |
| Filename | `filename` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_report:15 | - |
| Template Key | `key` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_report:16 | - |
| Template Name | `name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_report:17 | - |
| Category | `catagory` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_report:18 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.company | xb_report:19 | - |
| Parameter | `parameter_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | report.template.parameter | xb_report:21 | - |
| Output type | `output_type` | Selection | Tùy chỉnh Xboss | - | - | docx | - | `OUT_TYPES` | xb_report:23 | - |
| Use Python Docx | `use_python_docx` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_report:24 | - |
| Model | `model_id` | Selection | Tùy chỉnh Xboss | - | - | - | - | `_list_all_models` | xb_report:25 | - |
| Template File Cancel | `file_cancel` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | xb_report:26 | - |
| Password | `password` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_report:27 | - |
| Style | `style_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | report.template.style | xb_qweb_templates:7 | - |
| Sign Template | `sign_template_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | sign.template | xb_report_sign:6 | - |
| Sign Group | `sign_group_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | sign.group | xb_report_sign:7 | xb_sign_rule |
| Applicant Report Name | `report_name_applicant` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:7 | - |
| Use Password on Applicant | `is_using_password_applicant` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:8 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `key` | onchange | ['name'] | xb_report auto_generate_key |
| `name` | onchange | ['file'] | xb_report auto_generate_name |
| `output_type` | field_default | docx | xb_report |
| `use_python_docx` | field_default | - | xb_report |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `auto_generate_name` | file | name | xb_report/models/report_template_config.py:50 |
| `auto_generate_key` | name | key | xb_report/models/report_template_config.py:55 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `unique_key` | unique (key) | Key must be unique | xb_report/models/report_template_config.py:7 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_list_all_models`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_report | Tùy chỉnh Xboss | models/report_template_config.py:30 | Không | - | - | - | 1 | - | - | - |

### `auto_generate_key`
Decorator: `api.onchange('name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_report | Tùy chỉnh Xboss | models/report_template_config.py:55 | Không | - | key | - | - | - | - | gọi slugy |

### `auto_generate_name`
Decorator: `api.onchange('file')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_report | Tùy chỉnh Xboss | models/report_template_config.py:50 | Không | - | name | - | - | - | - | - |

### `get_template`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_report | Tùy chỉnh Xboss | models/report_template_config.py:60 | Không | - | - | - | - | - | - | - |

### `name_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_report | Tùy chỉnh Xboss | models/report_template_config.py:36 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `slugy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_report | Tùy chỉnh Xboss | models/report_template_config.py:63 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_config_template_report | Config Report Template | tree,form | - | - | xb_report |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_config | Config | menu_report_contract_template_parameter | - | xb_report |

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
| report_template_config_rule_multi_company | Report Template Config multi-company | [('company_id', 'in', company_ids + [False])] | - | - | xb_report |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | RWCD | xb_report |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `hr_recruitment.base.group_user` | - | hr_recruitment.group_applicant_cv_display |
| `xb_hr_recruitment_request.xb_hr_recruitment_request.group_user` | Recruitment Request Users | base.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_report/models/report_template_config.py:30 _list_all_models | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | xb_report/models/report_template_config.py:36 name_search | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| field_not_on_view | Thấp | xb_report/models/report_template_config.py:21 | Trường parameter_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_qweb_templates/models/report_config.py:7 | Trường style_id không có trên view nào đã quét |
