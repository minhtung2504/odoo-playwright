---
title: Report Template Union
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_report:report.template.union
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Report Template Union

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo mẫu biểu mẫu hợp nhất (Report Template Union) dùng để tổng hợp và phân tích dữ liệu từ nhiều nguồn khác nhau trong hệ thống. Bộ phận kế toán sử dụng báo cáo này để đối soát số liệu và lập báo cáo định kỳ. Dữ liệu được trích xuất từ các bảng dữ liệu liên quan dựa trên truy vấn SQL của hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng bảng phân tích (SQL view). Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu lấy từ các bảng dữ liệu liên quan được gộp trong truy vấn SQL của báo cáo.
- Các dòng dữ liệu được lọc dựa trên điều kiện từ hàm `_where_sql_query()` [Code].
- Dữ liệu được chọn dựa trên các điều kiện từ hàm `_union_sql_query()` [Code].
- Các dòng dữ liệu không thỏa mãn điều kiện trong `_where_sql_query()` sẽ bị loại bỏ khỏi báo cáo [Code].
- Các dòng dữ liệu không nằm trong tập hợp của `_union_sql_query()` sẽ không được hiển thị [Code].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị dữ liệu từ các nguồn khác nhau được hợp nhất trong một danh sách duy nhất. Báo cáo chia thành các khối dữ liệu dựa trên nội dung của truy vấn SQL.

Thứ tự sắp xếp và vị trí các dòng tổng được xác định bởi điều kiện trong truy vấn SQL của báo cáo. [Code]

Dòng tổng nằm trong kết quả truy vấn và được hiển thị theo thứ tự của các bản ghi trong danh sách kết quả. [Code]

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Name | Name | `name` | Tên của bản ghi | Lấy từ trường Name (name) | Tên của bản ghi (name) | [Code] |
| Report | Report | `report_id` | [?] | [?] | [?] | [?] |
| Template | Template | `template_id` | [?] | [?] | [?] | [?] |
| Model Name | Model Name | `res_model` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Name | Report | Template | Model Name |
|---|---|---|---|
| Bản ghi 1 | Báo cáo A | Mẫu 1 | Model X |
| Bản ghi 2 | Báo cáo B | Mẫu 2 | Model Y |
| Bản ghi 3 | Báo cáo C | Mẫu 1 | Model X |

Kiểm tra phép tính:
Số lượng bản ghi (3) = Bản ghi 1 + Bản ghi 2 + Bản ghi 3.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Name lấy từ đâu?
Lấy từ trường Name (name). Nguồn: Tên của bản ghi (name). Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng. Người dùng sử dụng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7 để phân tích dữ liệu.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
