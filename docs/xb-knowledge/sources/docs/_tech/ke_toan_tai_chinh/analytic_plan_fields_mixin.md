# Hồ sơ kỹ thuật: `analytic.plan.fields.mixin`

Mô tả: Analytic Plan Fields  
Loại: abstract  
Thuộc tính: _description=Analytic Plan Fields

## Số liệu

- Trường: 2 (Xboss 2, chuẩn bị sửa 0)
- Hàm: 13 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 2, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_analytic | Tùy chỉnh Xboss | define | models/analytic_plan_fields_mixin.py:10 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Project Account | `account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.analytic.account | xb_analytic:15 | - |
| Analytic Account | `auto_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_auto_account` | account.analytic.account | xb_analytic:19 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `auto_account_id` | compute | ['analytic_plan_id'] | xb_analytic |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `auto_account_id` | `_compute_auto_account` | Không | analytic_plan_id | xb_analytic/models/analytic_plan_fields_mixin.py:28 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_account_id` | lambda self: self._get_plan_fnames() | At least one analytic account must be set | xb_analytic/models/analytic_plan_fields_mixin.py:78 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_account_id`
Decorator: `api.constrains(lambda self: self._get_plan_fnames())`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_analytic | Tùy chỉnh Xboss | models/analytic_plan_fields_mixin.py:78 | Không | - | - | - | - | - | At least one analytic account must be set | gọi _get_plan_fnames |

### `_compute_auto_account`
Decorator: `api.depends_context('analytic_plan_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_analytic | Tùy chỉnh Xboss | models/analytic_plan_fields_mixin.py:28 | Không | - | auto_account_id | - | - | - | - | - |

### `_get_account_node_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_analytic | Tùy chỉnh Xboss | models/analytic_plan_fields_mixin.py:74 | Không | - | - | - | - | - | - | - |

### `_get_analytic_accounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_analytic | Tùy chỉnh Xboss | models/analytic_plan_fields_mixin.py:48 | Không | - | - | - | - | - | - | gọi _get_plan_fnames |

### `_get_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_analytic | Tùy chỉnh Xboss | models/analytic_plan_fields_mixin.py:55 | Không | - | - | - | - | - | - | gọi _get_analytic_accounts |

### `_get_mandatory_plans`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_analytic | Tùy chỉnh Xboss | models/analytic_plan_fields_mixin.py:59 | Không | - | - | - | - | 1 | - | - |

### `_get_plan_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_analytic | Tùy chỉnh Xboss | models/analytic_plan_fields_mixin.py:71 | Không | - | - | - | - | - | - | - |

### `_get_plan_fnames`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_analytic | Tùy chỉnh Xboss | models/analytic_plan_fields_mixin.py:44 | Không | - | - | - | - | - | - | - |

### `_get_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_analytic | Tùy chỉnh Xboss | models/analytic_plan_fields_mixin.py:96 | Có | 0/1 | - | - | - | - | - | gọi _patch_view |

### `_inverse_auto_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_analytic | Tùy chỉnh Xboss | models/analytic_plan_fields_mixin.py:33 | Không | - | - | - | - | - | - | - |

### `_patch_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_analytic | Tùy chỉnh Xboss | models/analytic_plan_fields_mixin.py:100 | Không | - | - | - | - | - | - | gọi _get_account_node_context,_get_plan_domain |

### `_search_auto_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_analytic | Tùy chỉnh Xboss | models/analytic_plan_fields_mixin.py:37 | Không | - | - | - | - | - | - | - |

### `fields_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_analytic | Tùy chỉnh Xboss | models/analytic_plan_fields_mixin.py:85 | Có | 0/2 | - | - | - | - | - | gọi _get_plan_domain |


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
| sudo | Trung bình | xb_analytic/models/analytic_plan_fields_mixin.py:59 _get_mandatory_plans | Chạy quyền hệ thống (1 chỗ) |
| field_not_on_view | Thấp | xb_analytic/models/analytic_plan_fields_mixin.py:15 | Trường account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_analytic/models/analytic_plan_fields_mixin.py:19 | Trường auto_account_id không có trên view nào đã quét |
