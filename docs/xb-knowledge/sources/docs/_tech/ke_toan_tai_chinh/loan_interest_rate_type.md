# Hồ sơ kỹ thuật: `loan.interest.rate.type`

Mô tả: Interest Rate Type  
Loại: model  
Kế thừa: `mail.thread`  
Thuộc tính: _description=Interest Rate Type

## Số liệu

- Trường: 11 (Xboss 11, chuẩn bị sửa 0)
- Hàm: 12 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_management | Tùy chỉnh Xboss | define | models/loan_interest_rate_type.py:10 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:15 | - |
| Type | `type` | Selection | Tùy chỉnh Xboss | True | - | - | - | `fixed` = Fixed Rate; `floating` = Floating Rate | xb_loan_management:19 | - |
| Fixed Rate | `fixed_rate` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:25 | - |
| Floating Rates | `floating_rate_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | loan.floating.rate | xb_loan_management:30 | - |
| Rate Period | `interest_rate_period` | Selection | Tùy chỉnh Xboss | True | - | year | - | `week` = Per Week; `month` = Per Month; `year` = Per Year | xb_loan_management:34 | - |
| Fixed Days of Year | `fixed_days_of_year` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_loan_management:39 | - |
| Days of Year | `days_of_year` | Integer | Tùy chỉnh Xboss | - | - | 365 | - | - | xb_loan_management:43 | - |
| Fixed Days of Month | `fixed_days_of_month` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_loan_management:47 | - |
| Days of Month | `days_of_month` | Integer | Tùy chỉnh Xboss | - | - | 30 | - | - | xb_loan_management:52 | - |
| Product | `product_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self._get_default_product() | - | product.product | xb_loan_management:56 | - |
| Expiry Rate Type | `expiry_rate_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | loan.interest.rate.type | xb_loan_management:61 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `days_of_month` | field_default | 30 | xb_loan_management |
| `days_of_year` | field_default | 365 | xb_loan_management |
| `fixed_days_of_month` | field_default | - | xb_loan_management |
| `fixed_days_of_year` | field_default | - | xb_loan_management |
| `interest_rate_period` | field_default | year | xb_loan_management |
| `name` | onchange | ['type'] | xb_loan_management _onchange_type |
| `product_id` | field_default | lambda self: self._get_default_product() | xb_loan_management |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_type` | type | name | xb_loan_management/models/loan_interest_rate_type.py:84 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_fixed_days` | fixed_days_of_month, fixed_days_of_year, days_of_month, days_of_year | You must set Days of Year being positive; You must set Days of Year being positive | xb_loan_management/models/loan_interest_rate_type.py:67 |
| `_check_product_id` | product_id | The product '%s' is not in type of 'Loan'. You can only select the product in type of 'Loan'. Please select another product or set its type as 'Loan'. | xb_loan_management/models/loan_interest_rate_type.py:75 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_calculate_daily_rate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_interest_rate_type.py:126 | Không | - | - | - | - | - | The Rate Period '%s' is not supported! | gọi _get_days_of_month,_get_days_of_year |

### `_check_fixed_days`
Decorator: `api.constrains('fixed_days_of_month', 'fixed_days_of_year', 'days_of_month', 'days_of_year')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_interest_rate_type.py:67 | Không | - | - | - | - | - | You must set Days of Year being positive; You must set Days of Year being positive | - |

### `_check_product_id`
Decorator: `api.constrains('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_interest_rate_type.py:75 | Không | - | - | - | - | - | The product '%s' is not in type of 'Loan'. You can only select the product in type of 'Loan'. Please select another product or set its type as 'Loan'. | - |

### `_compute_display_name`
Decorator: `api.depends()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_interest_rate_type.py:211 | Không | - | - | - | - | - | - | gọi _get_display_name |

### `_get_daily_rates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_interest_rate_type.py:145 | Không | - | dt | - | - | - | - | gọi _calculate_daily_rate,_get_floating_rate_line |

### `_get_days_of_month`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_interest_rate_type.py:105 | Không | - | - | - | - | - | You may not pass year and month and dt at once to the method `_get_days_of_month()`. You may either leave it empty or pass dt only or pass year and month only. | - |

### `_get_days_of_year`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_interest_rate_type.py:95 | Không | - | - | - | - | - | - | - |

### `_get_default_product`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_interest_rate_type.py:92 | Không | - | - | - | - | - | - | ref xb_loan_management.service_loan |

### `_get_display_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_interest_rate_type.py:190 | Không | - | - | - | - | - | - | - |

### `_get_floating_rate_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_interest_rate_type.py:120 | Không | - | - | - | - | - | - | - |

### `_get_rates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_interest_rate_type.py:179 | Không | - | - | - | - | - | - | - |

### `_onchange_type`
Decorator: `api.onchange('type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_interest_rate_type.py:84 | Không | - | name | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| loan_interest_rate_type_action | Interest Rate Type | tree,form | - | - | xb_loan_management |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| loan_interest_rate_type_menu | Interest Rate Type | loan_configuration_main_menu | - | xb_loan_management |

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
| `base.group_user` | R--- | xb_loan_management |
| `xb_loan_management.group_loan_management_admin` | RWCD | xb_loan_management |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `xb_loan_management.group_loan_management_admin` | Administrator | group_loan_management_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| env_ref | Trung bình | xb_loan_management/models/loan_interest_rate_type.py:92 _get_default_product | Tham chiếu cứng: xb_loan_management.service_loan |
| field_not_on_view | Thấp | xb_loan_management/models/loan_interest_rate_type.py:61 | Trường expiry_rate_type_id không có trên view nào đã quét |
