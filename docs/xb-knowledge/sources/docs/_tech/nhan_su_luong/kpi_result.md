# Hồ sơ kỹ thuật: `kpi.result`

Mô tả: KPI Result  
Loại: model  
Thuộc tính: _description=KPI Result

## Số liệu

- Trường: 9 (Xboss 9, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 9, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| cc1_pa | Tùy chỉnh Xboss | define | models/kpi_assessment.py:8 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `appraisal_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.appraisal | cc1_pa:12 | - |
| - | `name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pa:13 | - |
| - | `line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | kpi.result.line | cc1_pa:14 | - |
| - | `date_from` | Date | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pa:15 | - |
| - | `date_to` | Date | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pa:16 | - |
| - | `total_score` | Float | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pa:17 | - |
| - | `total_score_employee` | Float | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pa:18 | - |
| - | `state` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pa:19 | - |
| - | `weight` | Float | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pa:20 | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Action mở màn hình

không có

## Menu

không có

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
| `base.group_user` | RWC- | cc1_pa |
| `xb_hr_appraisal.group_hr_appraisal_manager` | RWCD | cc1_pa |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `xb_hr_appraisal.xb_hr_appraisal.group_hr_appraisal_manager` | Administrator | xb_hr_appraisal.group_hr_appraisal_user |
| `hr_recruitment.base.group_user` | - | hr_recruitment.group_applicant_cv_display |
| `xb_hr_recruitment_request.xb_hr_recruitment_request.group_user` | Recruitment Request Users | base.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | cc1_pa/models/kpi_assessment.py:12 | Trường appraisal_id không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_pa/models/kpi_assessment.py:13 | Trường name không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_pa/models/kpi_assessment.py:14 | Trường line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_pa/models/kpi_assessment.py:15 | Trường date_from không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_pa/models/kpi_assessment.py:16 | Trường date_to không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_pa/models/kpi_assessment.py:17 | Trường total_score không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_pa/models/kpi_assessment.py:18 | Trường total_score_employee không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_pa/models/kpi_assessment.py:19 | Trường state không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_pa/models/kpi_assessment.py:20 | Trường weight không có trên view nào đã quét |
