# Hồ sơ kỹ thuật: `loan.payment.report`

Mô tả: Loan Payment Analysis  
Loại: model  
Thuộc tính: _description=Loan Payment Analysis, _auto=False

## Số liệu

- Trường: 14 (Xboss 14, chuẩn bị sửa 0)
- Hàm: 8 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 1, 'Trung bình': 0, 'Thấp': 14, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_management | Tùy chỉnh Xboss | define | report/loan_payment_report.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Date | `date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | xb_loan_management:10 | - |
| User | `user_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.users | xb_loan_management:11 | - |
| Description | `name` | Char | Tùy chỉnh Xboss | - | True | - | - | - | xb_loan_management:12 | - |
| Partner | `partner_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.partner | xb_loan_management:13 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.company | xb_loan_management:14 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.currency | xb_loan_management:15 | - |
| Account | `account_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | account.analytic.account | xb_loan_management:16 | - |
| General Account | `general_account_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | account.account | xb_loan_management:17 | - |
| Move | `move_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | account.move.line | xb_loan_management:18 | - |
| Product | `product_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | product.product | xb_loan_management:19 | - |
| Product Unit of Measure | `product_uom_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | uom.uom | xb_loan_management:20 | - |
| Amount | `amount` | Float | Tùy chỉnh Xboss | - | True | - | - | - | xb_loan_management:21 | - |
| Unit Amount | `unit_amount` | Integer | Tùy chỉnh Xboss | - | True | - | - | - | xb_loan_management:22 | - |
| # Entries | `nbr_entries` | Integer | Tùy chỉnh Xboss | - | True | - | - | - | xb_loan_management:23 | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_from`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | report/loan_payment_report.py:45 | Không | - | - | - | - | - | - | - |

### `_from_disbursement_payment_match`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | report/loan_payment_report.py:39 | Không | - | - | - | - | - | - | - |

### `_group_by`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | report/loan_payment_report.py:63 | Không | - | - | - | - | - | - | - |

### `_join`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | report/loan_payment_report.py:52 | Không | - | - | - | - | - | - | - |

### `_select`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | report/loan_payment_report.py:25 | Không | - | - | - | - | - | - | - |

### `_sub_select_disbursement_payment_match`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | report/loan_payment_report.py:33 | Không | - | - | - | - | - | - | - |

### `_where`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | report/loan_payment_report.py:57 | Không | - | - | - | - | - | - | - |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | report/loan_payment_report.py:72 | Không | - | - | - | 1 | - | - | gọi _from,_group_by,_join,_select,_where |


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

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_loan_management/report/loan_payment_report.py:72 init | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| field_not_on_view | Thấp | xb_loan_management/report/loan_payment_report.py:10 | Trường date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/report/loan_payment_report.py:11 | Trường user_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/report/loan_payment_report.py:12 | Trường name không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/report/loan_payment_report.py:13 | Trường partner_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/report/loan_payment_report.py:14 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/report/loan_payment_report.py:15 | Trường currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/report/loan_payment_report.py:16 | Trường account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/report/loan_payment_report.py:17 | Trường general_account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/report/loan_payment_report.py:18 | Trường move_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/report/loan_payment_report.py:19 | Trường product_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/report/loan_payment_report.py:20 | Trường product_uom_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/report/loan_payment_report.py:21 | Trường amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/report/loan_payment_report.py:22 | Trường unit_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/report/loan_payment_report.py:23 | Trường nbr_entries không có trên view nào đã quét |
