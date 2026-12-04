# Hồ sơ kỹ thuật: `xb.approval.summary.print.wizard`

Mô tả: Approval Summary Print Options (test)  
Loại: transient  
Thuộc tính: _description=Approval Summary Print Options (test)

## Số liệu

- Trường: 14 (Xboss 14, chuẩn bị sửa 0)
- Hàm: 8 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 2 (Xboss 2); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 2, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_approval_document_report | Tùy chỉnh Xboss | define | models/approval_summary_print_wizard.py:25 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Request | `request_id` | Many2one | Tùy chỉnh Xboss | True | True | - | - | xb.approval.request | xb_approval_document_report:29 | - |
| Preview zoom | `preview_scale` | Selection | Tùy chỉnh Xboss | - | - | 100 | - | `100` = 100%; `90` = 90%; `80` = 80% | xb_approval_document_report:35 | - |
| Body font (pt) | `body_font_pt` | Float | Tùy chỉnh Xboss | - | - | 12.0 | - | - | xb_approval_document_report:45 | - |
| Show source PDF in preview | `show_source_pdf_preview` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_approval_document_report:50 | - |
| Source PDF layout | `source_preview_mode` | Selection | Tùy chỉnh Xboss | True | - | legacy | - | `legacy` = Legacy (one image per PDF page); `seamless` = Seamless strips; `combined` = Seamless strips + flow with summary | xb_approval_document_report:56 | - |
| Trim white margins (source PDF) | `trim_white_margins` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_approval_document_report:69 | - |
| Source preview DPI | `preview_dpi` | Float | Tùy chỉnh Xboss | - | - | 0.0 | - | - | xb_approval_document_report:75 | - |
| Source PDF: all pages | `source_preview_all_pages` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_approval_document_report:81 | - |
| Source PDF from page | `source_preview_page_start` | Integer | Tùy chỉnh Xboss | - | - | 1 | - | - | xb_approval_document_report:87 | - |
| Source PDF through page | `source_preview_page_end` | Integer | Tùy chỉnh Xboss | - | - | 0 | - | - | xb_approval_document_report:92 | - |
| Hide executive summary | `hide_exec_summary` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_approval_document_report:98 | - |
| Hide conversation transcript | `hide_transcript` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_approval_document_report:103 | - |
| Compact transcript spacing | `compact_transcript` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_approval_document_report:108 | - |
| Preview | `preview` | Html | Tùy chỉnh Xboss | - | - | - | compute `_compute_preview` | - | xb_approval_document_report:113 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `body_font_pt` | field_default | 12.0 | xb_approval_document_report |
| `compact_transcript` | field_default | - | xb_approval_document_report |
| `hide_exec_summary` | field_default | - | xb_approval_document_report |
| `hide_transcript` | field_default | - | xb_approval_document_report |
| `preview` | compute | ['request_id', 'preview_scale', 'body_font_pt', 'trim_white_margins', 'source_preview_mode', 'preview_dpi', 'show_source_pdf_preview', 'source_preview_all_pages', 'source_preview_page_start', 'source_ | xb_approval_document_report |
| `preview_dpi` | field_default | - | xb_approval_document_report |
| `preview_scale` | field_default | 100 | xb_approval_document_report |
| `request_id` | default_get | - | xb_approval_document_report |
| `show_source_pdf_preview` | field_default | True | xb_approval_document_report |
| `show_source_pdf_preview` | default_get | - | xb_approval_document_report |
| `source_preview_all_pages` | field_default | True | xb_approval_document_report |
| `source_preview_all_pages` | default_get | - | xb_approval_document_report |
| `source_preview_mode` | field_default | legacy | xb_approval_document_report |
| `source_preview_mode` | default_get | - | xb_approval_document_report |
| `source_preview_page_end` | field_default | - | xb_approval_document_report |
| `source_preview_page_end` | default_get | - | xb_approval_document_report |
| `source_preview_page_start` | field_default | 1 | xb_approval_document_report |
| `source_preview_page_start` | default_get | - | xb_approval_document_report |
| `trim_white_margins` | field_default | True | xb_approval_document_report |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `preview` | `_compute_preview` | Không | request_id, preview_scale, body_font_pt, trim_white_margins, source_preview_mode, preview_dpi, show_source_pdf_preview, source_preview_all_pages, source_preview_page_start, source_preview_page_end, hi | xb_approval_document_report/models/approval_summary_print_wizard.py:213 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_source_preview_page_range` | source_preview_all_pages, source_preview_page_start, source_preview_page_end | Source PDF start page must be at least 1.; Source PDF end page cannot be before the start page. | xb_approval_document_report/models/approval_summary_print_wizard.py:167 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Download PDF Preview | `action_download_pdf_preview` | object | - | - | - | xb_approval_document_report |
| Print Summary PDF | `action_print_summary_pdf` | object | - | - | - | xb_approval_document_report |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_action_summary_pdf_download`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_summary_print_wizard.py:261 | Không | - | - | - | - | - | - | ref xb_approval_document_report.action_report_xb_approval_summary; mở ir.actions.report,ir.actions.act_window_close; gọi _wizard_print_context_options |

### `_check_source_preview_page_range`
Decorator: `api.constrains('source_preview_all_pages', 'source_preview_page_start', 'source_preview_page_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_summary_print_wizard.py:167 | Không | - | - | - | - | - | Source PDF start page must be at least 1.; Source PDF end page cannot be before the start page. | - |

### `_compute_preview`
Decorator: `api.depends('request_id', 'preview_scale', 'body_font_pt', 'trim_white_margins', 'source_preview_mode', 'preview_dpi', 'show_source_pdf_preview', 'source_preview_all_pages', 'source_preview_page_start', 'source_preview_page_end', 'hide_exec_summary', 'hide_transcript', 'compact_transcript')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_summary_print_wizard.py:213 | Không | - | preview | - | - | - | - | ref xb_approval_document_report.action_report_xb_approval_summary |

### `_source_preview_mode_flags`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_summary_print_wizard.py:119 | Không | - | - | - | - | - | - | - |

### `_wizard_print_context_options`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_summary_print_wizard.py:129 | Không | - | - | - | - | - | - | gọi _source_preview_mode_flags |

### `action_download_pdf_preview`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_summary_print_wizard.py:300 | Không | - | - | - | - | - | - | gọi _action_summary_pdf_download |

### `action_print_summary_pdf`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_summary_print_wizard.py:296 | Không | - | - | - | - | - | - | gọi _action_summary_pdf_download |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document_report | Tùy chỉnh Xboss | models/approval_summary_print_wizard.py:182 | Có | 0/7 | request_id, show_source_pdf_preview, source_preview_all_pages, source_preview_mode, source_preview_page_end, source_preview_page_start | - | - | - | - | - |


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
| `base.group_user` | RWCD | xb_approval_document_report |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| env_ref | Trung bình | xb_approval_document_report/models/approval_summary_print_wizard.py:213 _compute_preview | Tham chiếu cứng: xb_approval_document_report.action_report_xb_approval_summary |
| env_ref | Trung bình | xb_approval_document_report/models/approval_summary_print_wizard.py:261 _action_summary_pdf_download | Tham chiếu cứng: xb_approval_document_report.action_report_xb_approval_summary |
