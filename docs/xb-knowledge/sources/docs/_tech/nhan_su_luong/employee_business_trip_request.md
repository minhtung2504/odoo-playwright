# Hồ sơ kỹ thuật: `employee.business.trip.request`

Mô tả: Employee Business Trip Request  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Employee Business Trip Request, _check_company_auto=True

## Số liệu

- Trường: 39 (Xboss 39, chuẩn bị sửa 0)
- Hàm: 16 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 6 (Xboss 6); báo cáo 1; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 5, 'Thấp': 20, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_business_trip_management | Tùy chỉnh Xboss | define | models/business_trip_request.py:5 |
| xb_business_trip_approval | Tùy chỉnh Xboss | extend | models/employee_trip_request.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | - | True | - | - | - | xb_business_trip_management:11 | - |
| Employee/Requester | `employee_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.employee | xb_business_trip_management:12 | - |
| Request Department | `department_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.department | xb_business_trip_management:13 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | True | True | lambda self: self.env.company | - | res.company | xb_business_trip_management:16 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | True | lambda self: self.env.user.company_id.currency_id.id | - | res.currency | xb_business_trip_management:23 | - |
| Confirmed By | `confirm_user_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.users | xb_business_trip_management:25 | - |
| Approved By | `approve_user_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.users | xb_business_trip_management:26 | - |
| Request Date | `request_date` | Date | Tùy chỉnh Xboss | - | True | lambda self: fields.Date.today() | - | - | xb_business_trip_management:28 | - |
| Confirm Date | `confirm_date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | xb_business_trip_management:29 | - |
| Approved Date | `approve_date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | xb_business_trip_management:30 | - |
| Travel Purpose | `description` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_business_trip_management:32 | - |
| Analytic Account | `account_analytic_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.analytic.account | xb_business_trip_management:33 | - |
| From Location | `from_location` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_business_trip_management:35 | - |
| To Location | `to_location` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_business_trip_management:36 | - |
| City | `from_city` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_business_trip_management:38 | - |
| State | `from_state_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.state | xb_business_trip_management:39 | - |
| Country | `from_country_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country | xb_business_trip_management:40 | - |
| Street | `to_street` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_business_trip_management:42 | - |
| Street2 | `to_street_2` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_business_trip_management:43 | - |
| City | `to_city` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_business_trip_management:44 | - |
| State | `to_state_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.state | xb_business_trip_management:45 | - |
| Country | `to_country_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country | xb_business_trip_management:46 | - |
| Zip | `to_zip_code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_business_trip_management:47 | - |
| Request Departure Date | `request_departure_date` | Datetime | Tùy chỉnh Xboss | True | - | - | - | - | xb_business_trip_management:49 | - |
| Request Return Date | `request_return_date` | Datetime | Tùy chỉnh Xboss | True | - | - | - | - | xb_business_trip_management:50 | - |
| Travel By | `request_travel_method_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | business.trip.method | xb_business_trip_management:52 | - |
| Return By | `request_return_method_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | business.trip.method | xb_business_trip_management:53 | - |
| Return Mode Of Travel | `stay_method_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | business.trip.method | xb_business_trip_management:54 | xb_business_trip_management |
| Phone/Mobile | `phone` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_business_trip_management:55 | - |
| Email | `email` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_business_trip_management:56 | - |
| Available Departure Date | `available_departure_date` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | xb_business_trip_management:58 | - |
| Available Return Date | `available_return_date` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | xb_business_trip_management:59 | - |
| Travel By | `travel_method_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | business.trip.method | xb_business_trip_management:60 | - |
| Return By | `return_method_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | business.trip.method | xb_business_trip_management:61 | - |
| Visa Agent | `visa_agent_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_business_trip_management:63 | - |
| Ticket Booking Agent | `ticket_booking_agent_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_business_trip_management:64 | - |
| States | `state` | Selection | Tùy chỉnh Xboss | - | - | draft | - | `draft` = Draft; `submitted` = Submitted; `confirmed` = Confirmed; `approved` = Approved; `returned` = Returned; `rejected` = Rejected; `expense_submitted` = Expenses Submitted; `cancelled` = Cancelle | xb_business_trip_management:66 | - |
| Details | `employee_travel_expense_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.expense | xb_business_trip_management:76 | - |
| - | `employee_travel_expense_sheet_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.expense.sheet | xb_business_trip_management:77 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | field_default | lambda self: self.env.company | xb_business_trip_management |
| `currency_id` | field_default | lambda self: self.env.user.company_id.currency_id.id | xb_business_trip_management |
| `department_id` | onchange | ['employee_id'] | xb_business_trip_management onchange_employee |
| `request_date` | field_default | lambda self: fields.Date.today() | xb_business_trip_management |
| `state` | field_default | draft | xb_business_trip_management |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `onchange_employee` | employee_id | department_id | xb_business_trip_management/models/business_trip_request.py:80 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Submit | `action_submit` | object | state != 'draft' | - | - | xb_business_trip_management |
| Confirm | `action_confirm` | object | state != 'submitted' | - | - | xb_business_trip_management |
| Approve | `action_approve` | object | state != 'confirmed' | - | - | xb_business_trip_management |
| Reject | `action_reject` | object | state not in ('confirmed', 'submitted') | - | - | xb_business_trip_management |
| Send Email | `action_send_business_trip_details_email` | object | state in ('draft', 'cancel') | - | Send email to employees now? | xb_business_trip_management |
| Reset To Draft | `action_draft` | object | state not in ('rejected', 'submitted', 'cancelled') | - | - | xb_business_trip_management |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_approve_expense`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_business_trip_management | Tùy chỉnh Xboss | models/business_trip_request.py:136 | Không | - | - | tạo hr.expense.sheet | - | - | - | gọi _get_default_expense_sheet_values |

### `_can_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_business_trip_management | Tùy chỉnh Xboss | models/business_trip_request.py:130 | Không | - | - | - | - | - | You must be a expense officer to approve. | - |

### `_can_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_business_trip_management | Tùy chỉnh Xboss | models/business_trip_request.py:122 | Không | - | - | - | - | - | You must be department manager or expense officer to confirm. | - |

### `_get_default_expense_sheet_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_business_trip_management | Tùy chỉnh Xboss | models/business_trip_request.py:109 | Không | - | - | - | - | - | - | - |

### `_get_trip_approval_request_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_business_trip_approval | Tùy chỉnh Xboss | models/employee_trip_request.py:7 | Không | - | - | - | - | - | - | - |

### `action_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_business_trip_management | Tùy chỉnh Xboss | models/business_trip_request.py:154 | Không | - | approve_date, approve_user_id, state | - | - | 1 | - | gọi _can_approve,write |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_business_trip_management | Tùy chỉnh Xboss | models/business_trip_request.py:171 | Không | - | state | - | - | - | - | gọi write |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_business_trip_management | Tùy chỉnh Xboss | models/business_trip_request.py:146 | Không | - | confirm_date, confirm_user_id, state | - | - | - | - | gọi _can_confirm,write |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_business_trip_management | Tùy chỉnh Xboss | models/business_trip_request.py:165 | Không | - | state | - | - | - | - | gọi write |

### `action_reject`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_business_trip_management | Tùy chỉnh Xboss | models/business_trip_request.py:168 | Không | - | state | - | - | - | - | gọi write |

### `action_send_business_trip_details_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_business_trip_management | Tùy chỉnh Xboss | models/business_trip_request.py:174 | Không | - | - | - | - | - | - | ref xb_business_trip_management.mail_template_business_trip_details; send_mail |

### `action_submit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_business_trip_management | Tùy chỉnh Xboss | models/business_trip_request.py:162 | Không | - | state | - | - | - | - | gọi write |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_business_trip_management | Tùy chỉnh Xboss | models/business_trip_request.py:86 | Có | 0/2 | - | tạo ? | - | - | - | - |

### `onchange_employee`
Decorator: `api.onchange('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_business_trip_management | Tùy chỉnh Xboss | models/business_trip_request.py:80 | Không | - | department_id | - | - | - | - | - |

### `validate_trip_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_business_trip_management | Tùy chỉnh Xboss | models/business_trip_request.py:101 | Không | - | - | - | - | - | The travel date must be earlier than the return date.; The expense amount cannot be negative | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_business_trip_management | Tùy chỉnh Xboss | models/business_trip_request.py:92 | Có | 0/2 | - | - | - | - | - | gọi validate_trip_info |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| employee_business_trip_request_action | Business Trip Request | tree,form | [] | {} | xb_business_trip_management |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_business_trip_request | Business Trip | hr_expense.menu_hr_expense_my_expenses | - | xb_business_trip_management |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| business_trip_request_report | Business Trip Request Report | qweb-pdf | xb_business_trip_approval.trip_request_to_sign_form | paperformat_a4_landscape | xb_business_trip_approval |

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
| `base.group_user` | RWCD | xb_business_trip_management |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | xb_business_trip_management/models/business_trip_request.py:154 action_approve | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_business_trip_management/models/business_trip_request.py:174 action_send_business_trip_details_email | Tham chiếu cứng: xb_business_trip_management.mail_template_business_trip_details |
| sensitive_button_no_group | Trung bình | xb_business_trip_management/views/business_trip_request.xml employee_business_trip_request_view_form | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_business_trip_management/views/business_trip_request.xml employee_business_trip_request_view_form | Nút Approve (action_approve) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_business_trip_management/views/business_trip_request.xml employee_business_trip_request_view_form | Nút Reset To Draft (action_draft) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | xb_business_trip_management/models/business_trip_request.py:25 | Trường confirm_user_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/business_trip_request.py:26 | Trường approve_user_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/business_trip_request.py:30 | Trường approve_date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/business_trip_request.py:38 | Trường from_city không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/business_trip_request.py:39 | Trường from_state_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/business_trip_request.py:40 | Trường from_country_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/business_trip_request.py:42 | Trường to_street không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/business_trip_request.py:43 | Trường to_street_2 không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/business_trip_request.py:44 | Trường to_city không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/business_trip_request.py:45 | Trường to_state_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/business_trip_request.py:46 | Trường to_country_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/business_trip_request.py:47 | Trường to_zip_code không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/business_trip_request.py:54 | Trường stay_method_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/business_trip_request.py:58 | Trường available_departure_date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/business_trip_request.py:59 | Trường available_return_date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/business_trip_request.py:60 | Trường travel_method_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/business_trip_request.py:61 | Trường return_method_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/business_trip_request.py:63 | Trường visa_agent_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/business_trip_request.py:64 | Trường ticket_booking_agent_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_business_trip_management/models/business_trip_request.py:77 | Trường employee_travel_expense_sheet_ids không có trên view nào đã quét |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Submit

- Điểm vào: Submit (hàm action_submit)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_business_trip_management (models/business_trip_request.py:162), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Send Email

- Điểm vào: Send Email (hàm action_send_business_trip_details_email)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_business_trip_management (models/business_trip_request.py:174), Tùy chỉnh Xboss, không gọi super
- Tác động phụ: send_mail
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Reject

- Điểm vào: Reject (hàm action_reject)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_business_trip_management (models/business_trip_request.py:168), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Reset To Draft

- Điểm vào: Reset To Draft (hàm action_draft)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_business_trip_management (models/business_trip_request.py:165), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Confirm

- Điểm vào: Confirm (hàm action_confirm)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_business_trip_management (models/business_trip_request.py:146), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _can_confirm; write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Approve

- Điểm vào: Approve (hàm action_approve)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_business_trip_management (models/business_trip_request.py:154), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _can_approve; write
- Chạy quyền hệ thống (sudo) ở: xb_business_trip_management:154
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_business_trip_management (models/business_trip_request.py:86), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
