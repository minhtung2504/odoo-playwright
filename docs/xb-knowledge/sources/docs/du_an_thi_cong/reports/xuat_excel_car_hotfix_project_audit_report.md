---
title: Xuất Excel CAR
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: hotfix_project_audit_report:project_audit_car_xlsx_action_report
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Xuất Excel CAR

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Xuất Excel CAR được sử dụng để tổng hợp và xuất dữ liệu kiểm tra hiện trường dưới dạng tệp Excel. Bộ phận quản lý dự án và kỹ sư giám sát sử dụng báo cáo này để theo dõi các hạng mục kiểm tra, đánh giá chất lượng và tình trạng thực tế tại công trường. Dữ liệu được trích xuất từ các chứng từ kiểm tra hiện trường.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu project_audit_car_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được trích xuất từ mẫu Báo cáo không phù hợp.
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng dữ liệu dựa trên cấu trúc báo cáo CAR.
*   Các dòng dữ liệu được lọc và hiển thị dựa trên các trường trong báo cáo CAR.
*   Hệ thống sử dụng mẫu in Báo cáo không phù hợp định dạng Excel để xuất dữ liệu ra định dạng Excel.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo gồm 3 phần chính:

Phần đầu
Bao gồm tiêu đề và các hàng tiêu đề cột. Các ô tiêu đề được gộp nhóm để hiển thị các hạng mục liên quan.

Phần thân
Bao gồm các dòng dữ liệu của báo cáo. Thứ tự dòng được sắp xếp theo thứ tự chứng từ được chọn.

Phần cuối
Chưa xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| 1 | - | `'TUÂN THỦ' if data['car_report']['category'] == 'compliance' else ('HIỆN TRƯỜNG' if data['car_report']['category'] == 'o` | Phân loại loại hình báo cáo CAR | Hệ thống kiểm tra trường Loại hình báo cáo (category) của báo cáo CAR. Nếu giá trị là compliance thì hiển thị TUÂN THỦ, nếu giá trị là o thì hiển thị HIỆN TRƯỜNG | Loại hình báo cáo (category) | [Code] |
| (ô 2,3) | - | `car_text` | [?] | [?] | [?] | [?] |
| Vị trí kiểm tra | - | `car_text` | [?] | [?] | [?] | [?] |
| (ô 2,6) | - | `car_text ; car_text` | Nội dung văn bản của các báo cáo CAR | Kết hợp nội dung văn bản của báo hợp cáo CAR từ trường car_text | Nội dung văn bản của báo cáo CAR (car_text) | [Code] |
| (ô 2,7) | - | `car_text` | [?] | [?] | [?] | [?] |
| (ô 2,8) | - | `car_text` | [?] | [?] | [?] | [?] |
| Nhà thầu phụ | - | `car_text` | [?] | [?] | [?] | [?] |
| Đánh giá chất lượng | - | `car_text` | [?] | [?] | [?] | [?] |
| Ngày hoàn thành | - | `car_text` | Ngày hoàn thành của báo cáo CAR | Lấy từ trường car_text | Ngày hoàn thành (car__text) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo CAR cho phép xuất dữ liệu báo cáo kiểm soát chất lượng ra định dạng Excel để phục vụ việc quản lý và lưu trữ.

#### Các bước xuất báo cáo
1. Truy cập vào danh sách báo cáo CAR.
2. Chọn các báo cáo cần xuất bằng cách tích vào ô chọn.
3. Nhấn nút Xuất Excel.
4. Hệ thống sẽ tạo và tải về file Excel chứa dữ liệu báo cáo CAR.

#### Bảng cột


#### Ví dụ số liệu minh họa
Bảng sau hiển thị ví dụ số liệu minh họa cho báo cáo CAR với các dòng dữ liệu giả định.

| 1 | (ô 2,3) | Vị trí kiểm tra | (ô 2,6) | (ô 2,7) | (ô 2,8) | Nhà thầu phụ | Đánh giá chất lượng | Ngày hoàn thành |
|---|---|---|---|---|---|---|---|---|
| TUÂN THỦ | 10 | Kiểm tra A | Nội dung A | 5 | 2 | Nhà thầu A | Tốt | 01/01/2024 |
| HIỆN TRƯỜNG | 20 | Kiểm tra B | Nội dung B | 10 | 4 | Nhà thầu B | Khá | 02/01/2024 |
| TUÂN THỦ | 30 | Kiểm tra C | Nội dung C | 15 | 6 | Nhà thầu C | Trung bình | 03/01/2024 |

Phép tính kiểm tra:
10 + 20 = 30

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột 1 lấy từ đâu?
Hệ thống kiểm tra trường Loại hình báo cáo (category) của báo cáo CAR. Nếu giá trị là compliance thì hiển thị TUÂN THỦ, nếu giá trị là o thì hiển thị HIỆN TRƯỜNG. Nguồn: Loại hình báo cáo (category). Xem mục 7.

#### Cột (ô 2,6) lấy từ đâu?
Kết hợp nội dung văn bản của báo hợp cáo CAR từ trường car_text. Nguồn: Nội dung văn bản của báo cáo CAR. Xem mục 7.

#### Cột Ngày hoàn thành lấy từ đâu?
Lấy từ trường car_text. Nguồn: Ngày hoàn thành. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
