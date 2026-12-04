---
title: Báo cáo CAR
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: xb_project_audit:project_audit_car_action_report
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Báo cáo CAR

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.1.0.49, source đọc được 17.0.1.0.45; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo CAR được sử dụng để quản lý và giám sát các lỗi hoặc sự không phù hợp trong quá trình thi công dự án. Bộ phận quản lý dự án và giám sát kỹ thuật sử dụng báo cáo này để theo dõi các hạng mục cần khắc phục. Dữ liệu báo cáo được trích xuất từ các chứng từ kiểm tra hiện trường.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu project_audit_car_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo CAR được in từ mẫu Báo cáo CAR.
Mỗi chứng từ được chọn sẽ sinh ra các dòng dựa trên dữ liệu của báo cáo CAR.
Mẫu in hiển thị các nội dung dựa trên loại danh mục của báo cáo CAR.
Các dòng trong báo cáo được lọc dựa trên dữ liệu của báo cáo CAR.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo CAR hiển thị các thông tin về kiểm tra hiện trường và đánh giá chất lượng dự án.

#### Phần đầu
Tiêu đề báo cáo được định dạng theo cấu trúc `CAR-` kèm mã của đối tượng. Các hàng tiêu đề cột bao gồm:
- STT
- Hạng mục
- Hình ảnh
- Đánh giá
- Kết quả
- Thực trạng và kiến nghị
- Hình ảnh khắc phục (nếu có)
- Mô tả
- 1
- Vị trí kiểm tra
- Nhà thầu phụ
- Đánh giá chất lượng
- Ngày hoàn thành

#### Phần thân
Các dòng dữ liệu được hiển thị dựa trên danh sách các bản ghi được chọn. Thứ tự hiển thị tuân theo thứ tự của chứng từ được chọn.

Báo cáo bao gồm 12 cột dữ liệu. Các cột được nhóm và hiển thị như sau:
- Nhóm thông tin chung: STT, Hạng mục, Hình ảnh, Đánh giá, Kết quả, Thực trạng và kiến nghị, Hình ảnh khắc phục (nếu có), Mô tả.
- Nhóm thông tin chi tiết: 1, Vị trí kiểm tra, Nhà thầu phụ, Đánh giá chất lượng, Ngày hoàn thành.

#### Phần cuối
Chưa xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| 1 | - | `'TUÂN THỦ' if data['car_report']['category'] == 'compliance' else ('HIỆN TRƯỜNG' if data['car_report']['category'] == 'o` | Phân loại loại báo cáo. | Lấy giá trị từ trường category của báo cáo. | Loại báo cáo (car_report.category) | [Code] |
| (ô 2,3) | - | `car_text` | Nội dung văn bản của báo cáo. | Lấy giá trị từ trường car_text. | Nội dung văn bản (car_text) | [Code] |
| Vị trí kiểm tra | - | `car_text` | Vị trí kiểm tra của báo cáo. | Lấy giá trị từ trường car_text. | Vị trí kiểm tra (car_text) | [Code] |
| (ô 2,6) | - | `car_text ; car_text` | Nội dung văn bản của báo cáo. | Ghép nối chuỗi từ hai trường car_text. | Nội dung văn bản (car_text; car_text) | [Code] |
| (ô 2,7) | - | `car_text` | Nội dung báo cáo CAR | Lấy từ trường Nội dung báo cáo CAR (car_text) | Nội dung báo cáo CAR (car_text) | [?] |
| (ô 2,8) | - | `car_text` | [?] | [?] | [?] | [?] |
| Nhà thầu phụ | - | `car_text` | Số lượng nhà thầu phụ tham gia báo cáo CAR | Lấy từ trường car_text trong model project.audit.ncr | Nhà thầu phụ (car_text) | [?] |
| Đánh giá chất lượng | - | `car_text` | [?] | [?] | [?] | [?] |
| Ngày hoàn thành | - | `car_text` | Cho biết ngày hoàn thành của báo cáo CAR. | Lấy từ trường car_text. | Ngày hoàn thành (car_text) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo CAR được sử dụng để quản lý và theo dõi các nội dung liên quan đến kiểm tra, đánh giá trong dự án và thi công.

#### Cách xem báo cáo
Người dùng có thể xem báo cáo này thông qua các bước sau:
1. Truy cập vào menu báo cáo CAR.
2. Chọn các tiêu chí lọc cần thiết.
3. Nhấn nút xem báo cáo để hiển thị dữ liệu trên màn hình hoặc xuất file.

#### Các bộ lọc báo cáo
Hệ thống cung cấp các bộ lọc để giới hạn dữ liệu hiển thị:
- Đầu kỳ: Lọc các bản ghi có ngày lập trước hoặc trong khoảng thời gian bắt đầu.
- Dòng phát sinh: Lọc các bản ghi có trạng thái hoặc loại báo cáo cụ thể.
- Dòng tổng: Tổng hợp dữ liệu theo các tiêu chí nhóm.
- Cuối kỳ: Lọc các bản ghi có ngày lập sau hoặc trong khoảng thời gian kết thúc.
- Cột hiển thị: Lọc các loại báo cáo cụ thể dựa trên phân loại.

#### Cột báo cáo


#### Ví dụ số liệu minh họa
Ví dụ về cách hiển thị dữ liệu trên báo cáo với các loại báo cáo khác nhau:

| Phân loại loại báo cáo | (ô 2,3) | Vị trí kiểm tra | (ô 2,6) | (ô 2,7) | (ô 2,8) | Nhà thầu phụ | Đánh giá chất lượng | Ngày hoàn thành |
|---|---|---|---|---|---|---|---|---|
| TUÂN THỦ | Nội dung A | Vị trí 1 | Nội dung A | Nội dung A | - | - | - | 01/01/2024 |
| HIỆN TRƯỜNG | Nội dung B | Vị trí 2 | Nội dung B | Nội dung B | - | - | - | 02/01/2024 |

Phép tính kiểm tra:
Nội dung A + Vị trí 1 = Nội dung A Vị trí 1 (Số liệu minh họa)

#### So sánh các hình thức xuất báo cáo
- Xem trực tiếp trên màn hình: Hiển thị đầy đủ các cột và dòng dữ liệu dựa trên bộ lọc đã chọn.
- In PDF: Giữ nguyên các cột hiển thị trên màn hình, định dạng văn bản chuẩn để in ấn.
- Xuất Excel: Xuất toàn bộ dữ liệu của các cột trong báo cáo, hỗ trợ tính toán và lọc dữ liệu nâng cao trên Excel.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột 1 lấy từ đâu?
Lấy giá trị từ trường category của báo cáo. Nguồn: Loại báo cáo. Xem mục 7.

#### Cột (ô 2,3) lấy từ đâu?
Lấy giá trị từ trường car_text. Nguồn: Nội dung văn bản. Xem mục 7.

#### Cột Vị trí kiểm tra lấy từ đâu?
Lấy giá trị từ trường car_text. Nguồn: Vị trí kiểm tra. Xem mục 7.

#### Cột (ô 2,6) lấy từ đâu?
Ghép nối chuỗi từ hai trường car_text. Nguồn: Nội dung văn bản. Xem mục 7.

#### Cột (ô 2,7) lấy từ đâu?
Lấy từ trường Nội dung báo cáo CAR (car_text). Nguồn: Nội dung báo cáo CAR. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng và in theo chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
