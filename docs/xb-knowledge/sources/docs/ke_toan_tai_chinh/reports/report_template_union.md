---
title: Report Template Union
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_report:report.template.union
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Report Template Union

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Report Template Union được sử dụng để tổng hợp và phân tích dữ liệu từ nhiều nguồn khác nhau trong hệ thống. Bộ phận kế toán sử dụng báo cáo này để kiểm tra sự đồng nhất của dữ liệu và phục vụ công tác đối soát. Dữ liệu trong báo cáo được trích xuất từ các chứng từ kế toán và các bảng dữ liệu liên quan dựa trên truy vấn SQL.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng bảng phân tích (SQL view). Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [Code]

### Dữ liệu nào được đưa vào

*   Dữ liệu được lấy từ các chứng từ kế toán dựa trên truy vấn hợp nhất (Union) được định nghĩa trong hệ thống.
*   Hệ thống lọc dữ liệu dựa trên các điều kiện được xác định trong hàm truy vấn của báo cáo.
*   Dữ liệu được lọc theo các tiêu chí bao gồm trạng thái, công ty, khoảng ngày và loại tài khoản.
*   Các dòng không thỏa mãn điều kiện trong truy vấn hợp nhất sẽ bị loại bỏ khỏi báo cáo.
*   Dữ liệu được lấy từ các bảng dữ liệu liên quan đến báo cáo Template Union [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [Code]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo hiển thị dữ liệu từ truy vấn SQL và được tổ chức theo cấu trúc sau:

Các thành phần chính
Báo cáo bao gồm các cột dữ liệu được lấy từ truy vấn SQL. Các dòng dữ liệu được nhóm và sắp xếp dựa trên kết quả của truy vấn SQL từ hệ thống.

Thứ tự sắp xếp
Hệ thống sắp xếp các dòng dữ liệu dựa trên kết quả truy vấn SQL từ hệ thống.

Vị trí dòng tổng
Dòng tổng nằm trong kết quả truy vấn SQL từ hệ thống.

Lưu ý:
Hệ thống sử dụng truy vấn SQL để xác định cấu trúc và thứ tự hiển thị của báo cáo. [?]

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Name | Name | `name` | Tên của bản ghi. | Lấy từ trường Name. | Tên của bản ghi (name) | [Code] |
| Report | Report | `report_id` | Định danh báo cáo | Lấy từ trường ID báo cáo | ID báo cáo (report_id) | [Code] |
| Template | Template | `template_id` | [?] | [?] | [?] | [?] |
| Model Name | Model Name | `res_model` | Tên mô hình báo cáo | Lấy từ trường Model Name | Model Name (nhan) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [Code]

### Dòng tổng, số dư đầu kỳ và cuối kỳ

Không có dòng tổng riêng.

## 9. Ví dụ
Mức tin cậy: [Code]

### Báo cáo mẫu báo cáo hợp nhất

Báo cáo mẫu báo cáo hợp nhất hiển thị danh sách các mẫu báo cáo hiện có trong hệ thống. Người dùng có thể xem tên báo cáo, định danh báo cáo, mẫu báo cáo và tên mô hình báo cáo tương ứng.

#### Các bộ lọc
Báo cáo hỗ trợ các bộ lọc sau:
- Đầu kỳ: [?]
- Dòng phát sinh: [?]
- Dòng tổng: [?]
- Cuối kỳ: [?]
- Cột hiển thị: [?]

#### Cách xem báo cáo
- Xem trực tiếp trên màn hình: Hiển thị danh sách các mẫu báo cáo với các thông tin cơ bản.
- In PDF: Xuất báo cáo định dạng PDF.
- Xuất Excel: Xuất báo cáo định dạng Excel.

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| Name | Report | Template | Model Name |
|---|---|---|---|
| Báo cáo doanh thu | 1 | 10 | sales.report |
| Báo cáo chi phí | 2 | 20 | purchase.report |

Phép tính:
1 + 2 = 3 (Số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Name lấy từ đâu?
Lấy từ trường Name. Nguồn: Tên của bản ghi (name). Xem mục 7.

#### Cột Report lấy từ đâu?
Lấy từ trường ID báo cáo. Nguồn: ID báo cáo. Xem mục 7.

#### Cột Model Name lấy từ đâu?
Lấy từ trường Model Name. Nguồn: Model Name (nhan). Xem mục 7.

#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này. Người dùng cần sử dụng bộ lọc và nhóm theo các trường tại mục 7 để xem dữ liệu tổng hợp.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
