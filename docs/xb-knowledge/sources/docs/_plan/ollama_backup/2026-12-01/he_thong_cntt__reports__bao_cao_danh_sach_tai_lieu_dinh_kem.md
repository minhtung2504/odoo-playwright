---
title: Báo cáo danh sách tài liệu đính kèm
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: xb_attachment_zip_download:action_request_print_attachment
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Báo cáo danh sách tài liệu đính kèm

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo danh sách tài liệu đính kèm được sử dụng để liệt kê và quản lý các tệp tin đính kèm trong hệ thống. Nhân viên quản trị hoặc người dùng có quyền truy cập sử dụng báo cáo này để kiểm tra danh sách tài liệu, định dạng tệp và thời gian tạo. Báo cáo lấy dữ liệu từ các bản ghi tài liệu đính kèm trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In trên chứng từ. Định dạng tải về: xlsx (kiểu báo cáo controller). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [Code]

### Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các tài liệu đính kèm liên quan đến đối tượng được chọn.
*   Hệ thống lọc các dòng dựa trên danh sách tài liệu đính kèm (`attachment_ids`) của đối tượng.
*   Các dòng dữ liệu bao gồm thông tin tên tệp, định dạng tệp, người tạo, ngày tạo và loại tài liệu.
*   Chưa xác định [?] điều kiện loại bỏ dòng dữ liệu cụ thể.

### Bảng cột
| Cột | Tiêu đề | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|---|
| 1 | STT | - | `count` | Số thứ tự của tài liệu | Đếm số thứ tự trong danh sách | Chưa xác định [?] |
| 2 | Tên tệp | - | `filename` | Tên của tệp đính kèm | Lấy từ trường Tên tệp (`filename`) | Tên tệp (`filename`) |
| 3 | Định dạng | - | `dataformat` | Định dạng của tệp | Lấy từ trường Định dạng (`dataformat`) | Định dạng (`dataformat`) |
| 4 | Người tạo | - | `create_uname` | Tên người tạo tài liệu | Lấy từ trường Người tạo (`create_uname`) | Người tạo (`create_uname`) |
| 5 | Ngày tạo | - | `create_date` | Ngày tạo tài liệu | Lấy từ trường Ngày tạo (`create_date`) | Ngày tạo (`create_date`) |
| 6 | Loại | - | `type` | Loại của tài liệu | Lấy từ trường Loại (`type`) | Loại (`type`) |

### So sánh các cách xuất
*   Xem trực tiếp trên màn hình: Không có dữ liệu về hiển thị trên màn hình.
*   In PDF: Không có dữ liệu về hiển thị trên PDF.
*   Xuất Excel: Hệ thống hỗ trợ xuất tệp Excel từ mẫu báo cáo. Dữ liệu hiển thị bao gồm các cột: STT, Tên tệp, Định dạng, Người tạo, Ngày tạo và Loại.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các tài liệu đính kèm. Dữ liệu được chia thành các nhóm dựa trên các cột thông tin bao gồm: tên tệp, định dạng tệp, người tạo, ngày tạo và loại tài liệu.

Thứ tự sắp xếp của báo cáo được xác định dựa trên cột số thứ tự. Dòng tổng không có trong báo cáo này.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| (cột 1) | - | `count` | [?] | [?] | [?] | [?] |
| (cột 2) | - | `line.filename or ''` | [?] | [?] | [?] | [?] |
| (cột 3) | - | `line.dataformat or ''` | [?] | [?] | [?] | [?] |
| (cột 4) | - | `line.create_uname or ''` | [?] | [?] | [?] | [?] |
| (cột 5) | - | `line.create_date or ''` | [?] | [?] | [?] | [?] |
| (cột 6) | - | `line.type or ''` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| (cột 1) | - | `count` | [?] | [?] | [?] | [?] |
| (cột 2) | - | `line.filename or ''` | [?] | [?] | [?] | [?] |
| (cột 3) | - | `line.dataformat or ''` | [?] | [?] | [?] | [?] |
| (cột 4) | - | `line.create_uname or ''` | [?] | [?] | [?] | [?] |
| (cột 5) | - | `line.create_date or ''` | [?] | [?] | [?] | [?] |
| (cột 6) | - | `line.type or ''` | [?] | [?] | [?] | [?] |

Số liệu minh họa:

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| (cột 1) | - | `count` | [?] | [?] | [?] | [?] |
| (cột 2) | - | `line.filename or ''` | [?] | [?] | [?] | [?] |
| (cột 3) | - | `line.dataformat or ''` | [?] | [?] | [?] | [?] |
| (cột 4) | - | `line.create_uname or ''` | [?] | [?] | [?] | [?] |
| (cột 5) | - | `line.create_date or ''` | [?] | [?] | [?] | [?] |
| (cột 6) | - | `line.type or ''` | [?] | [?] | [?] | [?] |

Kiểm tra phép tính:
[?] = [?] + [?]

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
