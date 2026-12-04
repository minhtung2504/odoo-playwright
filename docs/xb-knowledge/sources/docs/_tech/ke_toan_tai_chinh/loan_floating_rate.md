# Hồ sơ kỹ thuật: `loan.floating.rate`

Mô tả: Floating Rate Line  
Loại: model  
Kế thừa: `mail.thread`  
Thuộc tính: _order=date_from desc, id, _description=Floating Rate Line

## Số liệu

- Trường: 4 (Xboss 4, chuẩn bị sửa 0)
- Hàm: 3 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 4, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_management | Tùy chỉnh Xboss | define | models/loan_floating_rate.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Rate | `rate` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:11 | - |
| Valid From | `date_from` | Date | Tùy chỉnh Xboss | True | - | fields.Date.today | - | - | xb_loan_management:12 | - |
| Valid To | `date_to` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_date_to` (lưu) | - | xb_loan_management:13 | - |
| Rate Type | `interest_date_type_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | loan.interest.rate.type | xb_loan_management:17 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `date_from` | field_default | fields.Date.today | xb_loan_management |
| `date_to` | compute | ['date_from', 'interest_date_type_id.floating_rate_ids.date_from'] | xb_loan_management |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `date_to` | `_compute_date_to` | Có | date_from, interest_date_type_id.floating_rate_ids.date_from | xb_loan_management/models/loan_floating_rate.py:26 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `date_from_unique` | UNIQUE(interest_date_type_id, date_from) | The date specified the Valid From must be unique per Rate Type. | xb_loan_management/models/loan_floating_rate.py:5 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_date_to`
Decorator: `api.depends('date_from', 'interest_date_type_id.floating_rate_ids.date_from')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_floating_rate.py:26 | Không | - | date_to | - | - | - | - | - |

### `_compute_display_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_floating_rate.py:49 | Không | - | - | - | - | - | - | gọi _get_display_name |

### `_get_display_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/loan_floating_rate.py:39 | Không | - | - | - | - | - | - | - |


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
| `account.group_account_user` | R--- | xb_loan_management |
| `xb_loan_management.group_loan_management_user` | RWCD | xb_loan_management |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |
| `xb_account_accountant.account.group_account_user` | Accountant | account.group_account_readonly |
| `xb_loan_management.group_loan_management_user` | User | account.group_account_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_loan_management/models/loan_floating_rate.py:11 | Trường rate không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_floating_rate.py:12 | Trường date_from không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_floating_rate.py:13 | Trường date_to không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/loan_floating_rate.py:17 | Trường interest_date_type_id không có trên view nào đã quét |
