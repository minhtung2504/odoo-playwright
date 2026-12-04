# Hồ sơ kỹ thuật: `reconciliation.ai.provider`

Mô tả: AI Provider  
Loại: abstract  
Thuộc tính: _description=AI Provider

## Số liệu

- Trường: 0 (Xboss 0, chuẩn bị sửa 0)
- Hàm: 12 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 2, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_reconciliation_extract | Tùy chỉnh Xboss | define | models/ai_provider.py:18 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_ai_format_error`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/ai_provider.py:59 | Không | - | - | - | - | - | - | gọi _ai_get_provider |

### `_ai_get_provider`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/ai_provider.py:71 | Không | - | - | - | - | - | - | - |

### `_ai_get_timeout`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/ai_provider.py:75 | Không | - | - | - | - | - | - | - |

### `_ai_is_transient_error`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/ai_provider.py:48 | Không | - | - | - | - | - | - | gọi _ai_get_provider |

### `_ai_openai_add_usage`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/ai_provider.py:136 | Không | - | - | - | - | - | - | - |

### `_ai_openai_client`
Decorator: `contextmanager`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/ai_provider.py:82 | Không | - | - | - | - | 1 | Please configure the OpenAI API key (xb_chatgpt_integration). | gọi _ai_get_timeout |

### `_ai_openai_format_error`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/ai_provider.py:166 | Không | - | - | - | - | - | - | - |

### `_ai_openai_is_transient_error`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/ai_provider.py:142 | Không | - | - | - | - | - | - | - |

### `_ai_openai_parse`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/ai_provider.py:93 | Không | - | - | - | - | - | The AI refused to answer: %s | gọi _ai_openai_add_usage,_ai_openai_client |

### `_ai_openai_retry_after`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/ai_provider.py:152 | Không | - | - | - | - | - | - | nuốt lỗi |

### `_ai_parse`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/ai_provider.py:33 | Không | - | - | - | - | - | - | gọi _ai_get_provider |

### `_ai_retry_after`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/ai_provider.py:53 | Không | - | - | - | - | - | - | gọi _ai_get_provider |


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
| sudo | Trung bình | xb_account_reconciliation_extract/models/ai_provider.py:82 _ai_openai_client | Chạy quyền hệ thống (1 chỗ) |
| silent_except | Trung bình | xb_account_reconciliation_extract/models/ai_provider.py:152 _ai_openai_retry_after | Bắt lỗi rồi bỏ qua im lặng |
