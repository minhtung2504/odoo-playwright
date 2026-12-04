# Hồ sơ kỹ thuật: `hr.leave.detail`

Mô tả: Time Off Details  
Loại: model  
Thuộc tính: _description=Time Off Details, _order=date_from desc, _auto=False

## Số liệu

- Trường: 11 (Xboss 11, chuẩn bị sửa 0)
- Hàm: 7 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 1, 'Trung bình': 0, 'Thấp': 3, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_holidays | Tùy chỉnh Xboss | define | reports/hr_leave_detail.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.employee | xb_hr_holidays:12 | - |
| Department | `department_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.department | xb_hr_holidays:13 | - |
| Date From | `date_from` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_holidays:15 | - |
| Date To | `date_to` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_holidays:16 | - |
| Date | `date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_holidays:17 | - |
| Days | `duration_days` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_holidays:18 | - |
| Hours | `duration_hours` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_holidays:19 | - |
| Time Off | `leave_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.leave | xb_hr_holidays:21 | - |
| Time Off Type | `leave_type_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | hr.leave.type | xb_hr_holidays:22 | - |
| Mode | `holiday_type` | Selection | Tùy chỉnh Xboss | - | True | - | - | `employee` = By Employee; `company` = By Company; `department` = By Department; `category` = By Employee Tag | xb_hr_holidays:23 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | - | True | - | - | `draft` = To Submit; `confirm` = To Approve; `refuse` = Refused; `validate1` = Second Approval; `validate` = Approved | xb_hr_holidays:28 | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_from`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_holidays | Tùy chỉnh Xboss | reports/hr_leave_detail.py:89 | Không | - | - | - | - | - | - | - |

### `_group_by`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_holidays | Tùy chỉnh Xboss | reports/hr_leave_detail.py:110 | Không | - | - | - | - | - | - | - |

### `_join`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_holidays | Tùy chỉnh Xboss | reports/hr_leave_detail.py:100 | Không | - | - | - | - | - | - | - |

### `_select`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_holidays | Tùy chỉnh Xboss | reports/hr_leave_detail.py:72 | Không | - | - | - | - | - | - | - |

### `_where`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_holidays | Tùy chỉnh Xboss | reports/hr_leave_detail.py:104 | Không | - | - | - | - | - | - | - |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_holidays | Tùy chỉnh Xboss | reports/hr_leave_detail.py:114 | Không | - | - | - | 1 | - | - | gọi _from,_group_by,_join,_select,_where |

### `read_group`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_holidays | Tùy chỉnh Xboss | reports/hr_leave_detail.py:36 | Có | 0/4 | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_leave_details_action | Time Off Details | pivot,search | - | {'search_default_ftr_date': 1} | xb_hr_holidays |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| hr_leave_details_menu | Time Off Details | hr_holidays.menu_hr_holidays_report | - | xb_hr_holidays |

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
| `hr_holidays.group_hr_holidays_manager` | RWCD | xb_hr_holidays |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `hr_holidays.group_hr_holidays_manager` | Administrator | hr_holidays.group_hr_holidays_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_hr_holidays/reports/hr_leave_detail.py:114 init | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| field_not_on_view | Thấp | xb_hr_holidays/reports/hr_leave_detail.py:15 | Trường date_from không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_holidays/reports/hr_leave_detail.py:16 | Trường date_to không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_holidays/reports/hr_leave_detail.py:23 | Trường holiday_type không có trên view nào đã quét |
