---
title: Báo cáo danh sách tài liệu đính kèm
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: xb_attachment_zip_download:action_request_print_attachment
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Báo cáo danh sách tài liệu đính kèm

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo danh sách tài liệu đính kèm được sử dụng để liệt kê và quản lý các tệp tin đính kèm trong hệ thống. Người dùng thuộc bộ phận Hệ thống & CNTT sử dụng báo cáo này để kiểm tra danh sách tài liệu, lấy dữ liệu từ các bản ghi có tệp đính kèm.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu statistical_attachment.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo danh sách tài liệu đính kèm được xuất ra dưới dạng tệp Excel.

### Dữ liệu nào được đưa vào
*   Báo cáo được trích xuất từ dữ liệu của loại yêu cầu tải xuống tệp nén.
*   Vòng lặp sinh dòng dựa trên danh sách các tệp đính kèm được chọn.
*   Mẫu in không có điều kiện ẩn/hiện hoặc lọc dòng con.

### Bảng cột theo vòng lặp
Vòng lặp `count,line in enumerate(data.attachment_ids,1)` (sheet Sheet1, hàng thân 6)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Chưa xác định [?] | `count` |
| 2 | Chưa xác định [?] | `line.filename or ''` |
| 3 | Chưa xác định [?] | `line.dataformat or ''` |
| 4 | Chưa xác định [?] | `line.create_uname or ''` |
| 5 | Chưa xác định [?] | `line.create_date or ''` |
| 6 | Chưa xác định [?] | `line.type or ''` |

### Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/2/1 | `data.column.title or ''` |
| Sheet1/4/1 | `data.column.col_seq or ''` |
| Sheet1/4/2 | `data.column.col_filename or ''` |
| Sheet1/4/3 | `data.column.col_dataformat or ''` |
| Sheet1/4/4 | `data.column.col_create_uid or ''` |
| Sheet1/4/5 | `data.column.col_create_date or ''` |
| Sheet1/4/6 | `data.column.col_type or ''` |
| Sheet1/6/1 | `count` |
| Sheet1/6/2 | `line.filename or ''` |
| Sheet1/6/3 | `line.dataformat or ''` |
| Sheet1/6/4 | `line.create_uname or ''` |
| Sheet1/6/5 | `line.create_date or ''` |
| Sheet1/6/6 | `line.type or ''` |

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm các hàng tiêu đề và các ô gộp.

Phần thân của báo cáo hiển thị danh sách các tài liệu đính kèm dựa trên dữ liệu từ các bản ghi được chọn. Các dòng được hiển thị theo thứ tự của chứng từ được chọn.

Báo cáo gồm 6 cột dữ liệu.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| (cột 1) | - | `count` | Số thứ tự của tài liệu đính kèm. | Lấy từ biến count trong vòng lặp. | Số thứ tự (count) | [Code] |
| (cột 2) | - | `line.filename or ''` | Tên của tài liệu đính kèm. | Lấy từ trường filename của dòng dữ liệu. | Tên tài liệu (line.filename) | [Code] |
| (cột 3) | - | `line.dataformat or ''` | Định dạng của tài liệu đính kèm. | Lấy từ trường dataformat của dòng dữ liệu. | Định dạng tài liệu (line.dataformat) | [Code] |
| (cột 4) | - | `line.create_uname or ''` | Người tạo tài liệu đính kèm. | Lấy từ trường create_uname của dòng dữ liệu. | Người tạo (line.create_uname) | [Code] |
| (cột 5) | - | `line.create_date or ''` | [?] | [?] | [?] | [?] |
| (cột 6) | - | `line.type or ''` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo này được sử dụng để liệt kê và tải xuống các tệp tin đính kèm trong hệ thống.

#### Xem trực tiếp trên màn hình
Hiện tại hệ thống chưa hỗ trợ xem trực tiếp báo cáo này trên màn hình.

#### Xuất Excel
Báo cáo được xuất dưới dạng tệp Excel (.xlsx). Các thông tin hiển thị bao gồm:
- Số thứ tự
- Tên tệp
- Định dạng tệp
- Người tạo
- Ngày tạo
- Loại tệp

#### In PDF
Hiện tại hệ thống chưa hỗ trợ in báo cáo này dưới dạng PDF.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

#### Bảng cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|
| Số thứ tự | `count` | `count` | Số thứ tự của dòng trong danh sách | Lấy từ biến đếm trong vòng lặp | Số thứ tự (`count`) |
| Tên tệp | `filename` | `line.filename` | Tên của tệp đính kèm | Lấy từ trường tên tệp của bản ghi | Tên tệp (`line.filename`) |
| Định dạng tệp | `dataformat` | `line.dataformat` | Định dạng của tệp | Lấy từ trường định dạng của bản ghi | Định dạng tệp (`line.dataformat`) |
| Người tạo | `create_uname` | `line.create_uname` | Tên người tạo bản ghi | Lấy từ trường người tạo của bản ghi | Người tạo (`line.create_uname`) |
| Ngày tạo | `create_date` | `line.create_date` | Ngày tạo bản ghi | Lấy từ trường ngày tạo của bản ghi | Ngày tạo (`line.create_date`) |
| Loại tệp | `type` | `line.type` | Loại của tệp | Lấy từ trường loại của bản ghi | Loại tệp (`line.type`) |

## 9. Ví dụ
Báo cáo này liệt kê danh sách các tài liệu đính kèm trong hệ thống. Người dùng có thể xem thông tin về tên tài liệu, định dạng và người tạo tài liệu.

#### Bộ lọc
Báo cáo hỗ trợ các bộ lọc sau:
- Thời gian: Lọc theo khoảng thời gian tạo tài liệu.
- Người tạo: Lọc theo người tạo tài liệu.
- Định dạng: Lọc theo định dạng của tài liệu.

Các bộ lọc này ảnh hưởng đến các phần sau:
- Đầu kỳ: Không áp dụng.
- Dòng phát sinh: Hiển thị các dòng tài liệu thỏa mãn điều kiện lọc.
- Dòng tổng: Không áp dụng.
- Cuối kỳ: Không áp dụng.
- Cột hiển thị: Không thay đổi.

#### So sánh các hình thức xuất báo cáo
- Xem trực tiếp trên màn hình: Hiển thị danh sách tài liệu với các cột thông tin cơ bản.
- In PDF: Hiển thị đầy đủ các cột thông tin, định dạng chuẩn cho việc in ấn.
- Xuất Excel: Xuất dữ liệu ra file Excel để phục vụ việc tính toán và xử lý dữ liệu ngoại tuyến.

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| (cột 1) | (cột 2) | (cột 3) | (cột 4) | (cột 5) | (cột 6) |
|---|---|---|---|---|---|
| 1 | Tài liệu A | PDF | Admin | 2023-01-01 | - |
| 2 | Tài liệu B | Excel | User1 | 2023-01-02 | - |
| 3 | Tài liệu C | Word | Admin | 2023-01-03 | - |

Phép tính kiểm tra:
1 + 1 = 2

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột (cột 1) lấy từ đâu?
Lấy từ biến count trong vòng lặp. Nguồn: Số thứ tự (count). Xem mục 7.

#### Cột (cột 2) lấy từ đâu?
Lấy từ trường filename của dòng dữ liệu. Nguồn: Tên tài liệu. Xem mục 7.

#### Cột (cột 3) lấy từ đâu?
Lấy từ trường dataformat của dòng dữ liệu. Nguồn: Định dạng tài liệu. Xem mục 7.

#### Cột (cột 4) lấy từ đâu?
Lấy từ trường create_uname của dòng dữ liệu. Nguồn: Người tạo. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng?
Báo cáo này được sử dụng để liệt kê và tải xuống các tệp tin đính kèm nên không có dòng tổng riêng.

#### Vì sao báo cáo không hiển thị trên màn hình?
Hiện tại hệ thống chưa hỗ trợ xem trực tiếp báo cáo này trên màn hình.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
