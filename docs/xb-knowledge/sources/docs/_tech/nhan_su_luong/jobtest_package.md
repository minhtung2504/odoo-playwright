# Hồ sơ kỹ thuật: `jobtest.package`

Mô tả: Jobtest Package  
Loại: model  
Thuộc tính: _description=Jobtest Package

## Số liệu

- Trường: 2 (Xboss 2, chuẩn bị sửa 0)
- Hàm: 7 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 4, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_jobtest | Tùy chỉnh Xboss | define | models/jobtest_package.py:11 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_jobtest:15 | - |
| Package ID | `package_id` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_jobtest:16 | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `create_auth_token`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_jobtest | Tùy chỉnh Xboss | models/jobtest_package.py:45 | Không | - | - | - | - | - | JobTest: ; JobTest: ; JobTest: ; JobTest:  | gọi get_jobtest_api_url,get_jobtest_headers |

### `extend_jobtest_package`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_jobtest | Tùy chỉnh Xboss | models/jobtest_package.py:157 | Không | - | - | - | - | - | JobTest: ; Empty response from JobTest API; JobTest: ; JobTest: ; f'JobTest: {str(e)}'; Invalid response format from JobTest API; JobTest: ; JobTest:  | gọi get_jobtest_api_url,get_jobtest_headers |

### `get_jobtest_api_url`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_jobtest | Tùy chỉnh Xboss | models/jobtest_package.py:33 | Không | - | - | - | - | 1 | - | - |

### `get_jobtest_base_url`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_jobtest | Tùy chỉnh Xboss | models/jobtest_package.py:37 | Không | - | - | - | - | 1 | - | - |

### `get_jobtest_headers`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_jobtest | Tùy chỉnh Xboss | models/jobtest_package.py:19 | Không | - | - | - | - | 2 | JobTest:  | - |

### `get_jobtest_report_url`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_jobtest | Tùy chỉnh Xboss | models/jobtest_package.py:41 | Không | - | - | - | - | 1 | - | - |

### `get_jobtest_result`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_jobtest | Tùy chỉnh Xboss | models/jobtest_package.py:96 | Không | - | data, state | - | - | - | JobTest: ; JobTest: ; JobTest: ; JobTest:  | gọi get_jobtest_api_url,get_jobtest_headers |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_jobtest_package | Jobtest Package | tree,form | [] | {} | xb_jobtest |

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
| `base.group_system` | RWCD | xb_jobtest |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_system` | Settings | group_erp_manager, group_sanitize_override |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | xb_jobtest/models/jobtest_package.py:19 get_jobtest_headers | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_jobtest/models/jobtest_package.py:33 get_jobtest_api_url | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_jobtest/models/jobtest_package.py:37 get_jobtest_base_url | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_jobtest/models/jobtest_package.py:41 get_jobtest_report_url | Chạy quyền hệ thống (1 chỗ) |
