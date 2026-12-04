# Hồ sơ kỹ thuật: `vendor.bill.ocr.request`

Mô tả: Vendor Bill OCR Request  
Loại: model  
Thuộc tính: _description=Vendor Bill OCR Request, _order=id desc

## Số liệu

- Trường: 12 (Xboss 12, chuẩn bị sửa 0)
- Hàm: 22 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 2 (Xboss 2); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 6, 'Thấp': 2, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | define | models/vendor_bill_ocr_request.py:22 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Request ID | `name` | Char | Tùy chỉnh Xboss | True | True | / | - | - | xb_purchase_vendor_bill_ocr:27 | - |
| Purchase Order | `purchase_order_id` | Many2one | Tùy chỉnh Xboss | True | True | - | - | purchase.order | xb_purchase_vendor_bill_ocr:34 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `purchase_order_id.company_id` | res.company | xb_purchase_vendor_bill_ocr:35 | - |
| PDF File | `pdf_file` | Binary | Tùy chỉnh Xboss | True | - | - | - | - | xb_purchase_vendor_bill_ocr:36 | - |
| Filename | `pdf_filename` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_purchase_vendor_bill_ocr:37 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | - | True | queued | - | `queued` = Queued; `processing` = Processing; `ready` = Ready; `error` = Error | xb_purchase_vendor_bill_ocr:38 | - |
| Error Message | `error_message` | Text | Tùy chỉnh Xboss | - | True | - | - | - | xb_purchase_vendor_bill_ocr:44 | - |
| AI Raw Response | `raw_response` | Text | Tùy chỉnh Xboss | - | True | - | - | - | xb_purchase_vendor_bill_ocr:45 | - |
| Queue Job UUID | `queue_job_uuid` | Char | Tùy chỉnh Xboss | - | True | - | - | - | xb_purchase_vendor_bill_ocr:46 | - |
| Job Running | `is_job_running` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_job_running` | - | xb_purchase_vendor_bill_ocr:47 | - |
| Generated Inbound Bills | `inbound_bill_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | vendor.inbound.bill | xb_purchase_vendor_bill_ocr:48 | - |
| Bills Count | `inbound_bill_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_inbound_bill_count` | - | xb_purchase_vendor_bill_ocr:49 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | related | purchase_order_id.company_id | - |
| `inbound_bill_count` | compute | - | xb_purchase_vendor_bill_ocr |
| `is_job_running` | compute | - | xb_purchase_vendor_bill_ocr |
| `name` | field_default | / | xb_purchase_vendor_bill_ocr |
| `name` | create_override | - | xb_purchase_vendor_bill_ocr |
| `state` | field_default | queued | xb_purchase_vendor_bill_ocr |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `is_job_running` | `_compute_is_job_running` | Không | - | xb_purchase_vendor_bill_ocr/models/vendor_bill_ocr_request.py:51 |
| `inbound_bill_count` | `_compute_inbound_bill_count` | Không | - | xb_purchase_vendor_bill_ocr/models/vendor_bill_ocr_request.py:71 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Process Now | `action_requeue_ocr` | object | state != 'error' | - | - | xb_purchase_vendor_bill_ocr |
| Match PO | `action_match_po` | object | state != 'ready' | - | - | xb_purchase_vendor_bill_ocr |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_build_po_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_bill_ocr_request.py:576 | Không | - | - | - | - | - | - | - |

### `_call_ai_service`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_bill_ocr_request.py:670 | Không | - | raw_response | tạo ? | - | 1 | PDF file is empty.; Could not extract content from PDF file.; ChatGPT did not find any invoice data from the PDF file.; Cannot read PDF file: %s; f'Transient AI error on chunk {chunk_idx}: {parse_err} | nuốt lỗi; gọi _build_po_context,_check_ai_configured,_get_ai_retry_after,_is_transient_ai_error,_split_pages_into_invoice_chunks,write |

### `_check_ai_configured`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_bill_ocr_request.py:95 | Không | - | - | - | - | 1 | This feature is not available yet. Please contact your system administrator to set up the Artificial Intelligence (AI) connection before using it. | - |

### `_check_overwritable`
Decorator: `staticmethod`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_bill_ocr_request.py:424 | Không | - | - | - | - | - | Invoice (Serial: %s, Number: %s) is already approved or linked to receipts / a Vendor Bill and cannot be overwritten by OCR. | - |

### `_clean_tax_rate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_bill_ocr_request.py:564 | Không | - | - | - | - | - | - | - |

### `_compute_inbound_bill_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_bill_ocr_request.py:71 | Không | - | inbound_bill_count | - | - | - | - | - |

### `_compute_is_job_running`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_bill_ocr_request.py:51 | Không | - | is_job_running | - | - | - | - | - |

### `_einvoice_key`
Decorator: `staticmethod`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_bill_ocr_request.py:431 | Không | - | - | - | - | - | - | - |

### `_find_synced_einvoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_bill_ocr_request.py:444 | Không | - | - | - | - | 1 | - | gọi _einvoice_key |

### `_get_ai_retry_after`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_bill_ocr_request.py:127 | Không | - | - | - | - | - | - | nuốt lỗi |

### `_is_transient_ai_error`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_bill_ocr_request.py:120 | Không | - | - | - | - | - | - | - |

### `_job_on_fail_ocr`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_bill_ocr_request.py:112 | Không | - | error_message, state | - | - | - | - | - |

### `_merge_into_synced_einvoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_bill_ocr_request.py:458 | Không | - | is_selected, match_score, ocr_request_id, po_line_id, purchase_id, sequence | - | - | - | Invoice %s has already been imported as Vendor Bill %s.; Invoice %s is already linked to Purchase Order %s.; Duplicate invoice detected (Serial: %s, Number: %s) already processed on this PO. | gọi _check_overwritable,write |

### `_merge_invoice_chunk`
Decorator: `staticmethod`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_bill_ocr_request.py:513 | Không | - | - | - | - | - | - | - |

### `_parse_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_bill_ocr_request.py:521 | Không | - | - | - | - | - | - | - |

### `_split_pages_into_invoice_chunks`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_bill_ocr_request.py:607 | Không | - | - | - | - | - | - | - |

### `action_match_po`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_bill_ocr_request.py:55 | Không | - | - | - | - | - | - | mở ir.actions.client |

### `action_process_ocr`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_bill_ocr_request.py:137 | Không | - | datas, error_message, name, pdf_attachment_id, state | tạo ir.attachment; tạo ? | - | 1 | ChatGPT did not find any invoice data from the PDF file.; Duplicate invoice detected (Serial: %s, Number: %s) already processed on this PO.; Detected invoice MISMATCH with the Vendor on Purchase Order | gọi _call_ai_service,_check_overwritable,_clean_tax_rate,_find_synced_einvoice,_merge_into_synced_einvoice,_merge_invoice_chunk |

### `action_requeue_ocr`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_bill_ocr_request.py:101 | Không | - | error_message, queue_job_uuid, state | - | - | - | - | gọi write |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_bill_ocr_request.py:76 | Có | 1/0 | name | tạo ? | - | - | - | số CT vendor.bill.ocr.request |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_bill_ocr_request.py:88 | Có | 1/2 | - | - | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/vendor_bill_ocr_request.py:82 | Có | 0/2 | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_vendor_bill_ocr_request | Inbound Bill OCR Requests | tree,form | - | - | xb_purchase_vendor_bill_ocr |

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

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| vendor_bill_ocr_request_comp_rule | Vendor Bill OCR Request Multi-Company | ['\|', ('company_id', '=', False), ('company_id', 'in', company_ids)] | - | - | xb_purchase_vendor_bill_ocr |

## Số chứng từ

| Mã | Tên | Tiền tố | Số chữ số | Theo kỳ | Module |
|---|---|---|---|---|---|
| vendor.bill.ocr.request | Vendor Bill OCR Request | OCR/%(year)s/ | 5 | - | xb_purchase_vendor_bill_ocr |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `purchase.group_purchase_user` | RWC- | xb_purchase_vendor_bill_ocr |
| `purchase.group_purchase_manager` | RWCD | xb_purchase_vendor_bill_ocr |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `purchase.group_purchase_user` | User | base.group_user |
| `purchase.group_purchase_manager` | Administrator | group_purchase_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | xb_purchase_vendor_bill_ocr/models/vendor_bill_ocr_request.py:95 _check_ai_configured | Chạy quyền hệ thống (1 chỗ) |
| silent_except | Trung bình | xb_purchase_vendor_bill_ocr/models/vendor_bill_ocr_request.py:127 _get_ai_retry_after | Bắt lỗi rồi bỏ qua im lặng |
| sudo | Trung bình | xb_purchase_vendor_bill_ocr/models/vendor_bill_ocr_request.py:137 action_process_ocr | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_purchase_vendor_bill_ocr/models/vendor_bill_ocr_request.py:444 _find_synced_einvoice | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_purchase_vendor_bill_ocr/models/vendor_bill_ocr_request.py:670 _call_ai_service | Chạy quyền hệ thống (1 chỗ) |
| silent_except | Trung bình | xb_purchase_vendor_bill_ocr/models/vendor_bill_ocr_request.py:670 _call_ai_service | Bắt lỗi rồi bỏ qua im lặng |
| field_not_on_view | Thấp | xb_purchase_vendor_bill_ocr/models/vendor_bill_ocr_request.py:35 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_vendor_bill_ocr/models/vendor_bill_ocr_request.py:47 | Trường is_job_running không có trên view nào đã quét |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Process Now

- Điểm vào: Process Now (hàm action_requeue_ocr)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_purchase_vendor_bill_ocr (models/vendor_bill_ocr_request.py:101), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: write
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Match PO

- Điểm vào: Match PO (hàm action_match_po)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_purchase_vendor_bill_ocr (models/vendor_bill_ocr_request.py:55), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_purchase_vendor_bill_ocr (models/vendor_bill_ocr_request.py:76), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
