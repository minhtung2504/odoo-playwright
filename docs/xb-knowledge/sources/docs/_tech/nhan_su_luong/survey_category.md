# Hồ sơ kỹ thuật: `survey.category`

Mô tả: Survey Category  
Loại: model  
Thuộc tính: _description=Survey Category, _order=sequence, id

## Số liệu

- Trường: 5 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_survey | Tùy chỉnh Xboss | define | models/survey_category.py:5 |
| cc1_appraisal_survey_base | Tùy chỉnh Xboss | extend | models/survey_category.py:4 |
| cc1_survey | Tùy chỉnh Xboss | extend | models/survey_category.py:5 |
| cc1_survey_sop | Tùy chỉnh Xboss | extend | models/survey_category.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_survey:10 | - |
| - | `sequence` | Integer | Tùy chỉnh Xboss | - | - | 10 | - | - | xb_survey:11 | - |
| Performance Appraisal | `is_pa` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_appraisal_survey_base:7 | - |
| Survey Feedback | `is_survey_feedback` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_survey:8 | - |
| SOP Survey | `is_survey_sop` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_survey_sop:8 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `is_survey_sop` | action_context | True | cc1_survey_sop action_survey_sop_category |
| `sequence` | field_default | 10 | xb_survey |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_survey_category | Survey Category | tree,form | [] | {} | xb_survey |
| action_survey_sop_category | Survey Category | tree,form | [('is_survey_sop', '=', True)] | {'default_is_survey_sop': True} | cc1_survey_sop |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_survey_sop_category | Survey Category | cc1_survey_sop.survey_sop_menu_config | - | cc1_survey_sop |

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
| `survey.group_survey_user` | R--- | xb_survey |
| `survey.group_survey_manager` | RWCD | xb_survey |
| `group_survey_sop_manager` | R--- | cc1_survey_sop |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `survey.group_survey_user` | User | - |
| `survey.group_survey_manager` | Administrator | group_survey_user |
| `cc1_survey_sop.group_survey_sop_manager` | SOP Manager | - |
