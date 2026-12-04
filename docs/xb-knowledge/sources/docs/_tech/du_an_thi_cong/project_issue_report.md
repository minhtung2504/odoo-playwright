# Hồ sơ kỹ thuật: `project.issue.report`

Mô tả: Project Issue Statistics  
Loại: model  
Thuộc tính: _description=Project Issue Statistics, _auto=False

## Số liệu

- Trường: 16 (Xboss 16, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 1, 'Trung bình': 0, 'Thấp': 10, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_project_issue | Tùy chỉnh Xboss | define | report/project_issue_report.py:7 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.company | xb_project_issue:12 | - |
| Date of Opening | `opening_date` | Datetime | Tùy chỉnh Xboss | - | True | - | - | - | xb_project_issue:13 | - |
| Date of Closing | `date_closed` | Datetime | Tùy chỉnh Xboss | - | True | - | - | - | xb_project_issue:15 | - |
| Last Stage Update | `date_last_stage_update` | Datetime | Tùy chỉnh Xboss | - | True | - | - | - | xb_project_issue:16 | - |
| Stage | `stage_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task.type | xb_project_issue:18 | - |
| # of Issues | `nbr_issues` | Integer | Tùy chỉnh Xboss | - | True | - | - | - | xb_project_issue:19 | - |
| Avg. Working Hours to Open | `working_hours_open` | Float | Tùy chỉnh Xboss | - | True | - | - | - | xb_project_issue:20 | - |
| Avg. Working Hours to Close | `working_hours_close` | Float | Tùy chỉnh Xboss | - | True | - | - | - | xb_project_issue:22 | - |
| Avg. Delay to Open | `delay_open` | Float | Tùy chỉnh Xboss | - | True | - | - | - | xb_project_issue:24 | - |
| Avg. Delay to Close | `delay_close` | Float | Tùy chỉnh Xboss | - | True | - | - | - | xb_project_issue:26 | - |
| - | `priority` | Selection | Tùy chỉnh Xboss | - | - | - | - | `0` = Low; `1` = Normal; `2` = High | xb_project_issue:28 | - |
| Project | `project_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | project.project | xb_project_issue:29 | - |
| Assigned to | `user_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.users | xb_project_issue:30 | - |
| Contact | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_project_issue:31 | - |
| # Emails | `email` | Integer | Tùy chỉnh Xboss | - | True | - | - | - | xb_project_issue:32 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `project_id` | action_context | active_id | xb_project_issue action_project_issue_report_filtered |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_project_issue | Tùy chỉnh Xboss | report/project_issue_report.py:34 | Không | - | - | - | 1 | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_project_issue_report | Issues Analysis | pivot,graph | - | {'search_default_year':1,'search_default_This Month':1,'search_default_project':1} | xb_project_issue |
| action_project_issue_report_filtered | Issues Analysis | pivot,graph | - | {             'search_default_year':1,             'search_default_This Month':1,             'search_default_project':1,             'search_default_project_id': [active_id],             'default_pro | xb_project_issue |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_project_issue_report_tree | - | project.menu_project_report | - | xb_project_issue |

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
| `project.group_project_manager` | RWCD | xb_project_issue |
| `project.group_project_user` | R--- | xb_project_issue |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `project.group_project_user` | User | base.group_user |
| `project.group_project_manager` | Administrator | group_project_user, mail.group_mail_template_editor |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_project_issue/report/project_issue_report.py:34 init | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| field_not_on_view | Thấp | xb_project_issue/report/project_issue_report.py:12 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_issue/report/project_issue_report.py:13 | Trường opening_date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_issue/report/project_issue_report.py:15 | Trường date_closed không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_issue/report/project_issue_report.py:16 | Trường date_last_stage_update không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_issue/report/project_issue_report.py:20 | Trường working_hours_open không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_issue/report/project_issue_report.py:22 | Trường working_hours_close không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_issue/report/project_issue_report.py:24 | Trường delay_open không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_issue/report/project_issue_report.py:26 | Trường delay_close không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_issue/report/project_issue_report.py:28 | Trường priority không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_issue/report/project_issue_report.py:32 | Trường email không có trên view nào đã quét |
