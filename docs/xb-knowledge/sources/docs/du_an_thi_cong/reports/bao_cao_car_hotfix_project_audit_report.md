---
title: Báo cáo CAR
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: hotfix_project_audit_report:project_audit_car_action_report
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Báo cáo CAR

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo CAR được sử dụng để ghi nhận và quản lý các lỗi hoặc sự không phù hợp trong quá trình kiểm tra tại công trường. Nhân viên quản lý dự án và kỹ sư giám sát sử dụng báo cáo này để trích xuất dữ liệu từ các biên bản kiểm tra hiện trường. Báo cáo này giúp theo dõi các hạng mục cần khắc phục và đảm bảo tiêu chuẩn kỹ thuật của dự án.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu project_audit_car_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo CAR được in từ chứng từ thuộc loại Báo cáo CAR.
Mỗi chứng từ được chọn sẽ sinh ra các dòng dựa trên dữ liệu của báo cáo CAR.
Mẫu in hiển thị các thông tin dựa trên danh mục của báo cáo CAR.
Các dòng báo cáo được lọc dựa trên dữ liệu có trong báo cáo CAR.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo CAR được trình bày với các nhóm tiêu đề gộp và các cột nội dung chính.

#### Phần đầu
Tiêu đề báo cáo được định dạng theo cấu trúc `CAR-` kèm mã định danh của đối tượng. Các hàng tiêu đề cột bao gồm các nhóm:
- Hạng mục: Gồm các cột STT, Hạng mục, Hình ảnh, Đánh giá, Kết quả, Thực trạng và kiến nghị, Hình ảnh khắc phục (nếu có), Mô tả.
- Chi tiết kiểm tra: Gồm các cột 1, Vị trí kiểm tra, Nhà thầu phụ, Đánh giá chất lượng, Ngày hoàn thành.

#### Phần thân
Các dòng dữ liệu được hiển thị theo thứ tự của chứng từ được chọn. Nội dung hiển thị bao gồm:
- Biên bản hiện trường: Hiển thị các thông tin dựa trên loại danh mục (Tuân thủ hoặc Hiện trường) và các nội dung văn bản liên quan đến thực trạng, kiến nghị và mô tả.
- Hình ảnh: Hiển thị hình ảnh và hình ảnh khắc phục (nếu có).

#### Phần cuối
Chưa xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| 1 | - | `'TUÂN THỦ' if data['car_report']['category'] == 'compliance' else ('HIỆN TRƯỜNG' if data['car_report']['category'] == 'o` | Phân loại loại hình báo cáo CAR | Dựa trên trường Category của báo cáo CAR. Nếu Category là compliance thì hiển thị HIỆN TRƯỜNG, nếu là o thì hiển thị HIỆN TRƯNG | Phân loại loại hình báo cáo CAR (Category) | [?] |
| (ô 2,3) | - | `car_text` | Nội dung báo cáo CAR | Lấy từ trường Nội dung báo cáo CAR (car_text) | Nội dung báo cáo CAR (car_text) | [Code] |
| Vị trí kiểm tra | - | `car_text` | Nội dung kiểm tra | Lấy từ trường Nội dung kiểm tra (car_text) | Nội dung kiểm tra (car_text) | [Code] |
| (ô 2,6) | - | `car_text ; car_text` | Nội dung báo cáo CAR | Kết hợp nội dung báo cáo CAR từ hai trường dữ liệu | Nội dung báo cáo CAR (car_text) | [Code] |
| (ô 2,7) | - | `car_text` | [?] | [?] | [?] | [?] |
| (ô 2,8) | - | `car_text` | [?] | [?] | [?] | [?] |
| Nhà thầu phụ | - | `car_text` | Số lượng nhà thầu phụ tham gia báo cáo CAR | Lấy giá trị từ trường Nhận (car_text) | Số lượng nhà thầu phụ (Nhận) | [?] |
| Đánh giá chất lượng | - | `car_text` | [?] | [?] | [?] | [?] |
| Ngày hoàn thành | - | `car_text` | Ngày hoàn thành của báo cáo CAR | Lấy từ trường car_text | Ngày hoàn thành (car__text) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo CAR được sử dụng để quản lý và theo dõi các hoạt động liên quan đến việc kiểm tra và đánh giá tại công trường.

#### Cách xem báo cáo
Người dùng có thể xem báo cáo CAR thông qua các hình thức sau:
*   Xem trực tiếp trên màn hình: Hiển thị danh sách các báo cáo CAR với các thông tin cơ bản.
*   In PDF: Xuất báo cáo ra định dạng PDF để lưu trữ hoặc gửi đi.
*   Xuất Excel: Xuất dữ liệu báo cáo ra file Excel để phục vụ việc tính toán và phân tích dữ liệu.

#### Cấu trúc báo cáo
Báo cáo bao gồm các cột thông tin sau:



#### Ví dụ số liệu minh họa
Ví dụ về cách hiển thị dữ liệu trên báo cáo với các thông tin giả định.

| 1 | (ô 2,3) | Vị trí kiểm tra | (ô 2,6) | (ô 2,7) | (ô 2,8) | Nhà thầu phụ | Đánh giá chất lượng | Ngày hoàn thành |
|---|---|---|---|---|---|---|---|---|
| HIỆN TRƯỜNG | Nội dung A | Kiểm tra A | Nội dung A | - | - | 2 | - | 2023-10-01 |
| HIỆN TRƯỜNG | Nội dung B | Kiểm tra B | Nội dung B | - | - | 5 | - | 2023-10-02 |
| HIỆN TRƯỜNG | Nội dung C | Kiểm tra C | Nội dung C | - | - | 3 | - | 2023-10-03 |

Kiểm tra phép tính:
Nội dung A + Kiểm tra A = Nội dung A (Số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột 1 lấy từ đâu?
Dựa trên trường Category của báo cáo CAR. Nếu Category là compliance thì hiển thị HIỆN TRƯỜNG, nếu là o thì hiển thị HIỆN TRƯNG. Nguồn: Phân loại loại hình báo cáo CAR (Category). Xem mục 7.

#### Cột (ô 2,3) lấy từ đâu?
Lấy từ trường Nội dung báo cáo CAR (car_text). Nguồn: Nội dung báo cáo CAR. Xem mục 7.

#### Cột Vị trí kiểm tra lấy từ đâu?
Lấy từ trường Nội dung kiểm tra (car_text). Nguồn: Nội dung kiểm tra. Xem mục 7.

#### Cột (ô 2,6) lấy từ đâu?
Kết hợp nội dung báo cáo CAR từ hai trường dữ liệu. Nguồn: Nội dung báo cáo CAR. Xem mục 7.

#### Cột Nhà thầu phụ lấy từ đâu?
Lấy giá trị từ trường Nhận (car_text). Nguồn: Số lượng nhà thầu phụ (Nhận). Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng và in theo chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
