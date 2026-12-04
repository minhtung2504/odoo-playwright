# Hồ sơ kỹ thuật: `re.loan.bank.advice.import.wizard`

Loại: transient  

## Số liệu

- Trường: 1 (Xboss 1, chuẩn bị sửa 0)
- Hàm: 19 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_extend | Tùy chỉnh Xboss | extend | wizards/re_loan_bank_advice_import_wizard.py:75 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | True | True | lambda self: self.env.company | - | res.company | xb_loan_extend:78 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | field_default | lambda self: self.env.company | xb_loan_extend |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_import_file` | file_data, file_name | - | xb_loan_extend/wizards/re_loan_bank_advice_import_wizard.py:539 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Download Template | `action_download_template` | object | - | - | - | xb_loan_extend |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_apply_internal_note_duplicates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | wizards/re_loan_bank_advice_import_wizard.py:383 | Không | - | error_message, status | - | - | - | - | - |

### `_build_preview_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | wizards/re_loan_bank_advice_import_wizard.py:265 | Không | - | currency_id, error_message, interest_line_id, journal_id, note_id, partner_bank_id, status | - | - | - | - | gọi _match_notes,_parse_amount,_parse_date,_raw_date_text,_resolve_bank_journal |

### `_check_internal_notes_still_free`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | wizards/re_loan_bank_advice_import_wizard.py:424 | Không | - | - | - | - | - | - | - |

### `_create_advice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | wizards/re_loan_bank_advice_import_wizard.py:602 | Không | - | - | tạo re.loan.bank.advice | - | - | The advice could not be confirmed, so no payment was created.  %s | - |

### `_header_label`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | wizards/re_loan_bank_advice_import_wizard.py:87 | Không | - | - | - | - | - | - | gọi _uses_vietnamese |

### `_is_header_row`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | wizards/re_loan_bank_advice_import_wizard.py:238 | Không | - | - | - | - | - | - | - |

### `_map_header`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | wizards/re_loan_bank_advice_import_wizard.py:220 | Không | - | - | - | - | - | - | gọi _header_label |

### `_match_notes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | wizards/re_loan_bank_advice_import_wizard.py:245 | Không | - | - | - | - | - | - | - |

### `_onchange_import_file`
Decorator: `api.onchange('file_data', 'file_name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | wizards/re_loan_bank_advice_import_wizard.py:539 | Không | - | - | - | - | - | - | gọi _apply_internal_note_duplicates,_build_preview_vals,_parse_file |

### `_parse_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | wizards/re_loan_bank_advice_import_wizard.py:505 | Không | - | - | - | - | - | - | - |

### `_parse_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | wizards/re_loan_bank_advice_import_wizard.py:467 | Không | - | - | - | - | - | - | nuốt lỗi |

### `_parse_file`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | wizards/re_loan_bank_advice_import_wizard.py:155 | Không | - | - | - | - | - | File format "%(ext)s" is not supported. Accepted formats: Excel (.xlsx) and CSV (.csv).; File format "%(ext)s" is not supported. Accepted formats: Excel (.xlsx) and CSV (.csv).; File format is not sup | - |

### `_raw_date_text`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | wizards/re_loan_bank_advice_import_wizard.py:496 | Không | - | - | - | - | - | - | - |

### `_resolve_bank_journal`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | wizards/re_loan_bank_advice_import_wizard.py:452 | Không | - | - | - | - | - | - | - |

### `_rows_to_dicts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | wizards/re_loan_bank_advice_import_wizard.py:190 | Không | - | - | - | - | - | The file is empty.; The import file does not match the template. %s; The file has no data rows. | gọi _is_header_row,_map_header |

### `_template_headers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | wizards/re_loan_bank_advice_import_wizard.py:150 | Không | - | - | - | - | - | - | gọi _uses_vietnamese |

### `_uses_vietnamese`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | wizards/re_loan_bank_advice_import_wizard.py:83 | Không | - | - | - | - | - | - | - |

### `action_create_advice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | wizards/re_loan_bank_advice_import_wizard.py:562 | Không | - | - | - | - | - | Choose an Excel or CSV file first.; Still missing: %s.; No valid line to build an advice from. Check the 'Status' column to fix the errors.; All lines of one advice must use the same currency.; An int | mở re.loan.bank.advice; gọi _check_internal_notes_still_free,_create_advice |

### `action_download_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | wizards/re_loan_bank_advice_import_wizard.py:93 | Không | - | - | tạo ir.attachment | - | - | openpyxl must be installed on the server to generate the template. In the meantime, build it by hand with these columns:  %s | mở ir.actions.act_url; gọi _header_label,_template_headers |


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
| silent_except | Trung bình | xb_loan_extend/wizards/re_loan_bank_advice_import_wizard.py:467 _parse_date | Bắt lỗi rồi bỏ qua im lặng |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: re_loan, re_loan_account
