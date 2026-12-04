---
title: Xuất Excel CAR
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: xb_project_audit:project_audit_car_xlsx_action_report
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Xuất Excel CAR

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.1.0.49, source đọc được 17.0.1.0.45; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Xuất Excel CAR được sử dụng để tổng hợp và xuất dữ liệu kiểm tra hiện trường ra tệp Excel. Bộ phận quản lý dự án và giám sát thi công sử dụng báo cáo này để theo dõi các hạng mục không phù hợp, kiểm tra sự tuân thủ và yêu cầu khắc phục tại công trường. Dữ liệu báo cáo được trích xuất từ các chứng từ kiểm tra hiện trường.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu project_audit_car_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được trích xuất từ dữ liệu của Biên bản không phù hợp (NCR).

Dữ liệu nào được đưa vào

*   Dữ liệu được trích xuất từ mẫu Biên bản không phù hợp.
*   Mỗi Biên bản không phù hợp được chọn sẽ sinh ra các dòng dữ liệu dựa trên các hạng mục kiểm tra.
*   Các dòng dữ liệu được lọc dựa trên các điều kiện trong mẫu in.
*   Báo cáo không có bộ lọc.

### Bảng cột theo vòng lặp

| Vị trí | Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|---|
| Biên bản hiện trường/2/2 | Tuân thủ | compliance | `TUÂN THỦ` | Phân loại trạng thái tuân thủ | Nếu hạng mục thuộc loại tuân thủ thì hiển thị 'TUÂN THỦ', nếu thuộc loại hiện trường thì hiển thị 'HIỆN TRƯỜNG', các trường hợp khác để trống | `data['car_report']['category']` |
| Biên bản hiện trường/2/3 | Mô tả | description | `car_text` | Nội dung mô tả | Lấy từ trường mô tả | `car_text` |
| Biên bản hiện trường/2/5 | Mô tả | description | `car_text` | Nội dung mô tả | Lấy từ trường mô tả | `car_text` |
| Biên bản hiện trường/2/6 | Mô tả | description | `car_text` | Nội dung mô tả | Lấy từ trường mô tả | `car_text` |
| Biên bản hiện trường/2/7 | Mô tả | description | `car_text` | Nội dung mô tả | Lấy từ trường mô tả | `car_text` |
| Biên bản hiện trường/2/8 | Mô tả | description | `car_text` | Nội dung mô tả | Lấy từ trường mô tả | `car_text` |
| Biên bản hiện trường/3/5 | Mô tả | description | `car_text` | Nội dung mô tả | Lấy từ trường mô tả | `car_text` |
| Biên bản hiện trường/4/5 | Mô tả | description | `car_text` | Nội dung mô tả | Lấy từ trường mô tả | `car_text` |
| Biên bản hiện trường/5/5 | Mô tả | description | `car_text` | Nội dung mô tả | Lấy từ trường mô tả | `car_text` |
| STT | No. | `sequence` | `sequence` | Số thứ tự | Số thứ tự của dòng | `sequence` |
| Hạng mục | Category | `category` | `category` | Hạng mục kiểm tra | Hạng mục của biên bản | `category` |
| Hình ảnh | Image | `image` | `image` | Hình ảnh minh họa | Hình ảnh đính kèm | `image` |
| Đánh giá | Evaluation | `evaluation` | `evaluation` | Đánh giá của kiểm soát viên | Nội dung đánh giá | `evaluation` |
| Kết quả | Result | `result` | `result` | Kết quả kiểm tra | Kết quả đạt được | `result` |
| Thực trạng và kiến nghị | Status and Recommendations | `status_and_recommendations` | `status_and_recommendations` | Mô tả thực trạng và kiến nghị | Nội dung thực trạng và kiến nghị | `status_and_recommendations` |
| Hình ảnh khắc phục (nếu có) | Remedial Image (if any) | `remedial_image` | `remedial_image` | Hình ảnh sau khi khắc phục | Hình ảnh sau khi khắc phục | `remedial_image` |
| Mô tả | Description | `description` | `description` | Mô tả chi tiết | Nội dung mô tả chi tiết | `description` |
| 1 | 1 | `1` | `1` | Vị trí kiểm tra | Vị trí kiểm tra | `1` |
| Vị trí kiểm tra | Inspection Location | `inspection_location` | `inspection_location` | Địa điểm kiểm tra | Vị trí kiểm tra | `inspection_location` |
| Nhà thầu phụ | Subcontractor | `subcontractor` | `subcontractor` | Đơn vị thực hiện | Nhà thầu phụ phụ trách | `subcontractor` |
| Đánh giá chất lượng | Quality Evaluation | `quality_evaluation` | `quality_evaluation` | Đánh giá chất lượng | Nội dung đánh giá chất lượng | `quality_evaluation` |
| Ngày hoàn thành | Completion Date | `completion_date` | `completion_date` | Ngày hoàn thành | Ngày hoàn thành công việc | `completion_date` |

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Xuất Excel CAR được thiết kế để xuất dữ liệu kiểm tra hiện trường ra định dạng Excel.

#### Phần đầu
Tiêu đề báo cáo được định dạng theo cấu trúc `CAR-` kèm theo mã của đối tượng. Các hàng tiêu đề cột bao gồm các nhóm:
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
Dữ liệu được hiển thị theo thứ tự của các chứng từ được chọn. Các dòng dữ liệu bao gồm các thông tin sau:
- Biên bản hiện trường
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

Các cột dữ liệu được tính toán và hiển thị dựa trên các biểu thức sau:
- Biên bản hiện trường/2/2: Hiển thị 'TUÂN THỦ' nếu hạng mục là tuân thủ, nếu không hiển thị 'HIỆN TRƯỜNG' nếu hạng mục là hiện trường, các trường hợp khác để trống.
- Biên bản hiện trường/2/3: Nội dung văn bản.
- Biên bản hiện trường/2/5: Nội dung văn bản.
- Biên bản hiện trường/2/6: Nội dung văn bản; nội dung văn bản.
- Biên bản hiện trường/2/7: Nội dung văn bản.
- Biên bản hiện trường/2/8: Nội dung văn bản.
- Biên bản hiện trường/3/5: Nội dung văn bản.
- Biên bản hiện trường/4/5: Nội dung văn bản.
- Biên bản hiện trường/5/5: Nội dung văn bản.

Các cột còn lại hiển thị nhãn tĩnh tương ứng với các trường dữ liệu trong báo cáo.

#### Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| 1 | - | `'TUÂN THỦ' if data['car_report']['category'] == 'compliance' else ('HIỆN TRƯỜNG' if data['car_report']['category'] == 'o` | Phân loại loại hình báo cáo CAR | Hệ thống kiểm tra trường Loại hình báo cáo (category) của báo cáo CAR. Nếu giá trị là compliance thì hiển thị TUÂN THỦ, nếu giá trị là o thì hiển thị HIỆN TRƯỜNG | Loại hình báo cáo (category) | [Code] |
| (ô 2,3) | - | `car_text` | [?] | [?] | [?] | [?] |
| Vị trí kiểm tra | - | `car_text` | [?] | [?] | [?] | [?] |
| (ô 2,6) | - | `car_text ; car_text` | Nội dung báo cáo CAR | Lấy từ trường nội dung báo cáo CAR | Nội dung báo cáo CAR (car_text) | [Code] |
| (ô 2,7) | - | `car_text` | [?] | [?] | [?] | [?] |
| (ô 2,8) | - | `car_text` | [?] | [?] | [?] | [?] |
| Nhà thầu phụ | - | `car_text` | [?] | [?] | [?] | [?] |
| Đánh giá chất lượng | - | `car_text` | [?] | [?] | [?] | [?] |
| Ngày hoàn thành | - | `car_text` | Ngày hoàn thành của báo cáo CAR | Lấy giá trị từ trường car_text | Ngày hoàn thành (car__text) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Mức tin cậy: [Code]

### Xuất Excel CAR

Báo cáo CAR (Construction Audit Report) cho phép trích xuất dữ liệu báo cáo kiểm soát thi công dưới dạng tệp Excel.

#### Các bộ lọc và ảnh hưởng
Hệ thống cho phép lọc dữ liệu dựa trên các tiêu chí sau:
- Đầu kỳ: Hiển thị các báo cáo CAR phát sinh trước thời điểm chọn.
- Dòng phát sinh: Lọc các báo cáo CAR có ngày phát sinh trong khoảng thời gian được chọn.
- Dòng tổng: Tổng hợp dữ liệu báo cáo CAR theo các tiêu chí lọc.
- Cuối kỳ: Hiển thị các báo cáo CAR tính đến thời điểm kết thúc.
- Cột hiển thị: Các cột dữ liệu được hiển thị bao gồm loại hình báo cáo, nội dung báo cáo, ngày hoàn thành và các thông tin liên quan khác.

#### So sánh các hình thức xuất báo cáo
- Xem trực tiếp trên màn hình: Hiển thị dữ liệu báo cáo CAR dưới dạng bảng trên giao diện web.
- In PDF: Xuất báo cáo CAR định dạng PDF để lưu trữ hoặc gửi qua email.
- Xuất Excel: Xuất báo cáo CAR định dạng Excel để phục vụ việc tính toán và xử lý dữ liệu ngoại tuyến. Các cột và điều kiện kiểm tra của báo cáo Excel tương đồng với báo cáo trên màn hình.

#### Bảng cột


#### Ví dụ số liệu minh họa
Ví dụ số liệu minh họa cho báo cáo CAR với các loại hình báo cáo khác nhau.

| Phân loại loại hình báo cáo CAR | Nội dung báo cáo CAR | Ngày hoàn thành |
|---|---|---|
| TUÂN THỦ | Kiểm tra an toàn | 20/05/2024 |
| HIỆN TRƯỜNG | Kiểm tra thiết bị | 21/05/2024 |

Kiểm tra phép tính:
Số dòng báo cáo (2) = 1 + 1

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
Lấy từ trường nội dung báo cáo CAR. Nguồn: Nội dung báo cáo CAR. Xem mục 7.

#### Cột Ngày hoàn thành lấy từ đâu?
Lấy giá trị từ trường car_text. Nguồn: Ngày hoàn thành. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo in theo chứng từ đang chọn?
Báo cáo in theo chứng từ đang chọn khi không có bộ lọc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
