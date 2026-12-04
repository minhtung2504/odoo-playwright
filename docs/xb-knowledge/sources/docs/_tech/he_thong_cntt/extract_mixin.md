# Hồ sơ kỹ thuật: `extract.mixin`

Mô tả: Base class to extract data from documents  
Loại: abstract  
Kế thừa: `mail.thread.main.attachment`  
Thuộc tính: _description=Base class to extract data from documents

## Số liệu

- Trường: 5 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 5 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 5, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_extract | Tùy chỉnh Xboss | define | models/extract_mixin.py:17 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Extract state | `extract_state` | Selection | Tùy chỉnh Xboss | True | - | no_extract_requested | - | `no_extract_requested` = No extract requested; `waiting_extraction` = Waiting extraction; `error_status` = An error occurred; `done` = Completed flow | xb_extract:23 | - |
| Extract status | `extract_status` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_extract:30 | - |
| Can show the  send button | `extract_can_show_send_button` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_show_send_button` | - | xb_extract:31 | - |
| - | `is_in_extractable_state` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_in_extractable_state` (lưu) | - | xb_extract:32 | - |
| - | `extract_state_processed` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_extract_state_processed` (lưu) | - | xb_extract:33 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `extract_can_show_send_button` | compute | ['is_in_extractable_state', 'extract_state', 'message_main_attachment_id'] | xb_extract |
| `extract_state` | field_default | no_extract_requested | xb_extract |
| `extract_state_processed` | compute | ['extract_state'] | xb_extract |
| `is_in_extractable_state` | compute | - | xb_extract |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `extract_can_show_send_button` | `_compute_show_send_button` | Không | is_in_extractable_state, extract_state, message_main_attachment_id | xb_extract/models/extract_mixin.py:46 |
| `is_in_extractable_state` | `_compute_is_in_extractable_state` | Có | - | xb_extract/models/extract_mixin.py:36 |
| `extract_state_processed` | `_compute_extract_state_processed` | Có | extract_state | xb_extract/models/extract_mixin.py:41 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_extract_state_processed`
Decorator: `api.depends('extract_state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_extract | Tùy chỉnh Xboss | models/extract_mixin.py:41 | Không | - | extract_state_processed | - | - | - | - | - |

### `_compute_is_in_extractable_state`
Decorator: `api.depends()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_extract | Tùy chỉnh Xboss | models/extract_mixin.py:36 | Không | - | - | - | - | - | - | - |

### `_compute_show_send_button`
Decorator: `api.depends('is_in_extractable_state', 'extract_state', 'message_main_attachment_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_extract | Tùy chỉnh Xboss | models/extract_mixin.py:46 | Không | - | extract_can_show_send_button | - | - | - | - | - |

### `_get_chatgpt_response`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_extract | Tùy chỉnh Xboss | models/extract_mixin.py:71 | Không | - | extract_state | tạo ? | - | 1 | - | - |

### `extract_content_from_attachment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_extract | Tùy chỉnh Xboss | models/extract_mixin.py:54 | Không | - | - | - | - | - | - | - |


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
| sudo | Trung bình | xb_extract/models/extract_mixin.py:71 _get_chatgpt_response | Chạy quyền hệ thống (1 chỗ) |
| field_not_on_view | Thấp | xb_extract/models/extract_mixin.py:23 | Trường extract_state không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_extract/models/extract_mixin.py:30 | Trường extract_status không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_extract/models/extract_mixin.py:31 | Trường extract_can_show_send_button không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_extract/models/extract_mixin.py:32 | Trường is_in_extractable_state không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_extract/models/extract_mixin.py:33 | Trường extract_state_processed không có trên view nào đã quét |
