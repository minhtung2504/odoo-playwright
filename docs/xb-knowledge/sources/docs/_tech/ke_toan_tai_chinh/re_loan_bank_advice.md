# Hồ sơ kỹ thuật: `re.loan.bank.advice`

Loại: model  

## Số liệu

- Trường: 2 (Xboss 2, chuẩn bị sửa 0)
- Hàm: 4 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 3 (Xboss 3); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_extend | Tùy chỉnh Xboss | extend | models/re_loan_bank_advice.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `payment_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_payment_count` | - | xb_loan_extend:9 | - |
| - | `move_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_payment_count` | - | xb_loan_extend:10 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `move_count` | compute | ['line_ids.payment_id', 'line_ids.payment_id.move_id'] | xb_loan_extend |
| `payment_count` | compute | ['line_ids.payment_id', 'line_ids.payment_id.move_id'] | xb_loan_extend |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `payment_count` | `_compute_payment_count` | Không | line_ids.payment_id, line_ids.payment_id.move_id | xb_loan_extend/models/re_loan_bank_advice.py:13 |
| `move_count` | `_compute_payment_count` | Không | line_ids.payment_id, line_ids.payment_id.move_id | xb_loan_extend/models/re_loan_bank_advice.py:13 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `action_view_payments` | object | payment_count == 0 | account.group_account_invoice | - | xb_loan_extend |
| - | `action_view_payment_moves` | object | move_count == 0 | account.group_account_readonly | - | xb_loan_extend |
| - | `action_link_existing_payment` | object | payment_id or state == 'cancelled' | account.group_account_invoice | - | xb_loan_extend |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_payment_count`
Decorator: `api.depends('line_ids.payment_id', 'line_ids.payment_id.move_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:13 | Không | - | move_count, payment_count | - | - | - | - | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:45 | Có | 1/0 | - | - | - | - | Cannot cancel %(advice)s while these payments are still posted: %(payments)s. Cancel the payments first, then cancel the advice. | - |

### `action_view_payment_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:32 | Không | - | res_id, views | - | - | - | - | - |

### `action_view_payments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/re_loan_bank_advice.py:19 | Không | - | res_id, views | - | - | - | - | - |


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

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: re_loan, re_loan_account
