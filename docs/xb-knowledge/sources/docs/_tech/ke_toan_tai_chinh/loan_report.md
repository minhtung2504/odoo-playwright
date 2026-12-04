# Hồ sơ kỹ thuật: `loan.report`

Mô tả: Loan Analysis  
Loại: model  
Thuộc tính: _description=Loan Analysis, _auto=False

## Số liệu

- Trường: 11 (Xboss 11, chuẩn bị sửa 0)
- Hàm: 2 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 1, 'Trung bình': 0, 'Thấp': 4, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_management | Tùy chỉnh Xboss | define | report/loan_report.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Ref. | `name` | Char | Tùy chỉnh Xboss | - | True | - | - | - | xb_loan_management:10 | - |
| Contract | `order_name` | Char | Tùy chỉnh Xboss | - | True | - | - | - | xb_loan_management:11 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | - | True | - | - | `draft` = Draft; `confirmed` = Confirmed; `paid` = Paid; `cancelled` = Cancelled | xb_loan_management:12 | - |
| Date | `date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | xb_loan_management:17 | - |
| Date Confirmed | `date_confirmed` | Date | Tùy chỉnh Xboss | - | True | - | - | - | xb_loan_management:18 | - |
| Due Date | `date_maturity` | Date | Tùy chỉnh Xboss | - | True | - | - | - | xb_loan_management:19 | - |
| Amount | `amount` | Float | Tùy chỉnh Xboss | - | True | - | - | - | xb_loan_management:20 | - |
| Partner | `partner_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.partner | xb_loan_management:21 | - |
| Transaction Type | `type` | Selection | Tùy chỉnh Xboss | - | True | - | - | `disbursement` = Disbursement; `refund` = Principal Refund; `interest` = Interest | xb_loan_management:22 | - |
| Loan Type | `loan_type` | Selection | Tùy chỉnh Xboss | - | True | - | - | `borrow` = Borrowing; `lend` = Lending | xb_loan_management:26 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.company | xb_loan_management:29 | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_query`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | report/loan_report.py:31 | Không | - | - | - | - | - | - | - |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | report/loan_report.py:227 | Không | - | - | - | 1 | - | - | gọi _get_query |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| loan_report_action | Loan Report & Analysis | pivot,graph | - | - | xb_loan_management |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| loan_report_menu | Loan Analysis | loan_management_report | - | xb_loan_management |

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
| rule_loan_report_multi_comp | Loan Report multi-company | [('company_id', 'in', company_ids + [False])] | - | - | xb_loan_management |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `xb_loan_management.group_loan_management_user` | R--- | xb_loan_management |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_loan_management.group_loan_management_user` | User | account.group_account_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_loan_management/report/loan_report.py:227 init | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| field_not_on_view | Thấp | xb_loan_management/report/loan_report.py:11 | Trường order_name không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/report/loan_report.py:12 | Trường state không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/report/loan_report.py:22 | Trường type không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/report/loan_report.py:29 | Trường company_id không có trên view nào đã quét |
