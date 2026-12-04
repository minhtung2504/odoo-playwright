---
title: Nhật ký thi công
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: xb_project_daily_log:report_project_daily_log
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Nhật ký thi công

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Nhật ký thi công được sử dụng để ghi lại diễn biến thi công hàng ngày tại công trường, phục vụ cho việc quản lý tiến độ và giám sát chất lượng. Báo cáo này dành cho kỹ sư hiện trường, cán bộ giám sát và quản lý dự án. Dữ liệu được lấy từ các chứng từ Nhật ký thi công trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu template_project_daily_log.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo Nhật ký thi công được trích xuất từ chứng từ Nhật ký thi công.

- Hệ thống duyệt qua danh sách các dòng liên quan đến mưa, nhân sự, máy móc, nghiệm thu vật liệu và nghiệm thu công việc để sinh dòng cho báo cáo.
- Các phần nội dung như Điều kiện thi công, Nhân sự và Máy móc, Nội dung công việc, Nội dung nghiệm thu, Sự cố và vấn đề, Kiến nghị, Giải quyết được ẩn hoặc hiện dựa trên cấu hình của từng mục tương ứng.
- Các dòng con trong phần Nghiệm thu vật liệu và Nghiệm thu công việc được lọc dựa trên trạng thái và các thuộc tính liên quan của từng dòng.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm các hàng tiêu đề và các ô gộp để định danh thông tin chung như Dự án, Tư vấn giám sát, Ngày báo cáo, Nhà thầu thi công và các thông tin về điều kiện thi công.

Phần thân của báo cáo bao gồm các nhóm dữ liệu sau:
- Nhóm Nhiệt độ và Lượng mưa: hiển thị các thông tin về nhiệt độ, thời điểm bắt đầu và kết thúc mưa, cùng với tổng lượng mưa.
- Nhóm Nhân sự và Máy móc: hiển thị danh sách nhân sự (Chức vụ, Số lượng) và danh sách máy móc thiết bị (Tên máy, Số lượng).
- Nhóm Nội dung công việc thực hiện: hiển thị nội dung công việc đã thực hiện trong ngày.
- Nhóm Nội dung nghiệm thu: hiển thị các mục nghiệm thu bao gồm Đối tượng nghiệm thu và Vị trí nghiệm thu.
- Nhóm Hồ sơ nghiệm thu: hiển thị danh sách hồ sơ bao gồm Số hồ sơ, Hạng mục, Thời gian bắt đầu/kết thúc và Trạng thái.
- Nhóm Công việc nghiệm thu: hiển thị Mã hồ sơ, Đối tượng nghiệm thu, Cấp nghiệm thu, Thời gian bắt đầu/kết thúc và Trạng thái.
- Nhóm Sự cố và Vấn đề: hiển thị mô tả sự cố và hành động khắc phục.
- Nhóm Kiến nghị: hiển thị kiến nghị của Nhà thầu và Tư vấn giám sát.
- Nhóm Giải quyết: hiển thị ý kiến giải quyết.

Thứ tự các dòng trong báo cáo được sắp xếp theo thứ tự chứng từ được chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Nhiệt độ / Temp (°C): / # | - | `i` | Số thứ tự của dòng dữ liệu nhiệt độ và lượng mưa. | Lấy giá trị từ biến i trong vòng lặp. | Số thứ tự (i) | [Code] |
| Nhiệt độ / Temp (°C): / Rain Start | - | `rain.rain_start_char or ''` | Thời điểm bắt đầu ghi nhận nhiệt độ hoặc lượng mưa. | Lấy giá trị từ trường rain_start_char (rain) hoặc để trống. | Thời điểm bắt đầu (rain.rain_start_char) | [Code] |
| Lượng mưa / Rainfall: / Rain End | - | `rain.rain_end_char or ''` | Thời điểm kết thúc ghi nhận nhiệt độ hoặc lượng mưa. | Lấy giá trị từ trường rain_end_char (rain) hoặc để trống. | Thời điểm kết thúc (rain.rain_end_char) | [Code] |
| Rain Sum | - | `("{:.2f` | Tổng lượng mưa tích lũy. | Lấy giá trị từ trường rain (rain) và định dạng số thập phân. | Tổng lượng mưa (rain) | [Code] |
| # | - | `i` | Số thứ tự của dòng trong bảng nhân sự và máy móc. | Lấy giá trị từ biến i trong vòng lặp. | Số thứ tự (i) | [Code] |
| Chức vụ / Position | - | `person.position_name or ''` | Chức vụ của nhân sự tham gia thi công. | Lấy giá trị từ trường position_name của dòng nhân sự. | Chức vụ (person.position_name) | [Code] |
| Số lượng | - | `person.quantity or ''` | Số lượng nhân sự hoặc máy móc. | Lấy giá trị từ trường quantity của dòng nhân sự hoặc máy móc. | Số lượng (person.quantity hoặc equip.quantity) | [Code] |
| # | - | `i` | [?] | [?] | [?] | [?] |
| Máy móc thiết bị | - | `equip.equipment_name or ''` | Cho biết tên máy móc thiết bị. | Lấy từ trường tên máy móc thiết bị (equip.equipment_name). | Tên máy móc thiết bị (equip.equipment_name) | [Code] |
| Số lượng | - | `equip.quantity or ''` | Cho biết số lượng máy móc thiết bị. | Lấy từ trường số lượng (equip.quantity). | Số lượng máy móc thiết bị (equip.quantity) | [Code] |
| # | - | `i` | Cho biết số thứ tự. | Lấy từ biến i trong vòng lặp. | Số thứ tự (i) | [Code] |
| Đối tượng nghiệm thu | - | `acc.acceptance_subject or ''` | Cho biết đối tượng nghiệm thu. | Lấy từ trường đối tượng nghiệm thu (acc.acceptance_subject). | Đối tượng nghiệm thu (acc.acceptance__subject) | [Code] |
| Vị trí nghiệm thu | - | `acc.acceptance_location or ''` | Cho biết vị trí thực hiện nghiệm thu. | Lấy từ trường Vị trí nghiệm thu (acceptance_location) của dòng dữ liệu. | Vị trí nghiệm thu (acceptance_location) | [Code] |
| Stt | - | `i` | Cho biết số thứ tự của dòng dữ liệu. | Tính dựa trên chỉ số của vòng lặp i. | Số thứ tự (i) | [Code] |
| Số hồ sơ | - | `acc.name or ''` | Cho biết số hồ sơ của dòng dữ liệu. | Lấy từ trường Số hồ sơ (name) của dòng dữ liệu. | Số hồ sơ (name) | [Code] |
| Hạng mục | - | `acc.wbs_id.name or ''` | Cho biết hạng mục của dòng dữ liệu. | Lấy từ trường Hạng mục (wbs_id.name) của dòng dữ liệu. | Hạng mục (wbs_id.name) | [Code] |
| Bắt đầu | - | `str(acc.start_datetime or '')` | [?] | [?] | [?] | [?] |
| Kết thúc | - | `str(acc.end_datetime or '')` | [?] | [?] | [?] | [?] |
| Trạng thái | - | `dict(acc._fields['state']._description_selection(o.env))[acc.state]` | [?] | [?] | [?] | [?] |
| Stt | - | `i` | [?] | [?] | [?] | [?] |
| Mã hồ sơ | - | `acc.name or ''` | Cho biết mã hồ sơ của đối tượng nghiệm thu. | Lấy giá trị từ trường Mã hồ sơ (acc.name). | Mã hồ sơ (acc.name) | [Code] |
| Đối tượng nghiệm thu | - | `acc.inspection_object or ''` | Cho biết đối tượng nghiệm thu của hồ sơ. | Lấy giá trị từ trường Đối tượng nghiệm thu (acc.inspection_object). | Đối tượng nghiệm thu (acc.inspection_object) | [Code] |
| Cấp nghiệm thu | - | `dict(acc._fields['acceptance_type']._description_selection(o.env))[acc.acceptance_type]` | Cho biết cấp độ nghiệm thu của hồ sơ. | Lấy giá trị từ trường Cấp nghiệm thu (acc.acceptance_type). | Cấp nghiệm thu (acc.acceptance_type) | [Code] |
| Bắt đầu | - | `str(acc.start_datetime or '')` | Cho biết thời điểm bắt đầu nghiệm thu. | Lấy giá trị từ trường Bắt đầu (acc.start_datetime). | Bắt đầu (acc.start__datetime) | [Code] |
| Kết thúc | - | `str(acc.end_datetime or '')` | Cho biết thời điểm kết thúc của dòng dữ liệu. | Lấy giá trị từ trường end_datetime của dòng dữ liệu. | Thời điểm kết thúc (end_datetime) | [Code] |
| Trạng thái | - | `dict(acc._fields['state']._description_selection(o.env))[acc.state]` | Cho biết trạng thái hiện tại của dòng dữ liệu. | Lấy giá trị từ trường state của dòng dữ liệu. | Trạng thái (state) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo Nhật ký thi công được sử dụng để ghi lại các hoạt động thi công hàng ngày, điều kiện thời tiết, nhân sự, máy móc và các nội dung nghiệm thu tại công trường.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ

Báo cáo in không có dòng tổng riêng.

#### Bảng cột

| Cột | Tiêu đề | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|---|
| 1 | Nhiệt độ / Temp (°C): / # | # | `i` | Số thứ tự | `i` | Số của dòng (`i`) |
| 2 | Nhiệt độ / Temp (°C): / Rain Start | Rain Start | `rain_start_char` | Thời điểm bắt đầu mưa | `rain.rain_start_char` | Giá trị của trường `rain_start_char` |
| 4 | Lượng mưa / Rainfall: / Rain End | Rain End | `rain_end_char` | Thời điểm kết thúc mưa | `rain.rain_end_char` | Giá trị của trường `rain_end_char` |
| 6 | Rain Sum | Rain Sum | `rain_sum` | Tổng lượng mưa | `("{:.2f` | Giá trị của trường `rain_sum` |
| 1 | # | # | `i` | Số thứ tự | `i` | Số của dòng (`i`) |
| 2 | Chức vụ / Position | Position | `position_name` | Tên chức vụ | `person.position_name` | Giá trị của trường `position_name` |
| 6 | Số lượng | Số lượng | `quantity` | Số lượng nhân sự | `person.quantity` | Giá trị của trường `quantity` |
| 1 | # | # | `i` | Số thứ tự | `i` | Số của dòng (`i`) |
| 2 | Máy móc thiết bị | Máy móc thiết bị | `equipment_name` | Tên máy móc | `equip.equipment_name` | Giá trị của trường `equipment_name` |
| 6 | Số lượng | Số lượng | `quantity` | Số lượng máy móc | `equip.quantity` | Giá trị của trường `quantity` |
| 1 | # | # | `i` | Số thứ tự | `i` | Số của dòng (`i`) |
| 2 | Đối tượng nghiệm thu | Đối tượng nghiệm thu | `acceptance_subject` | Đối tượng nghiệm thu | `acc.acceptance_subject` | Giá trị của trường `acceptance_subject` |
| 5 | Vị trí nghiệm thu | Vị trí nghiệm thu | `acceptance_location` | Vị trí nghiệm thu | `acc.acceptance_location` | Giá trị của trường `acceptance_location` |
| 1 | Stt | Stt | `i` | Số thứ tự | `i` | Số của dòng (`i`) |
| 2 | Số hồ sơ | Số hồ sơ | `name` | Tên hồ sơ | `acc.name` | Giá trị của trường `name` |
| 3 | Hạng mục | Hạng mục | `wbs_id.name` | Tên hạng mục | `acc.wbs_id.name` | Giá trị của trường `wbs_id.name` |
| 4 | Bắt đầu | Bắt đầu | `start_datetime` | Thời gian bắt đầu | `str(acc.start_datetime)` | Giá trị của trường `start_datetime` |
| 5 | Kết thúc | Kết thúc | `end_datetime` | Thời gian kết thúc | `str(acc.end_datetime)` | Giá trị của trường `end_datetime` |
| 6 | Trạng thái | Trạng thái | `state` | Trạng thái hồ sơ | `dict(acc._fields['state']._description_selection(o.env))[acc.state]` | Giá trị của trường `state` |
| 1 | Stt | Stt | `i` | Số thứ tự | `i` | Số của dòng (`i`) |
| 2 | Mã hồ sơ | Mã hồ sơ | `name` | Mã hồ sơ | `acc.name` | Giá trị của trường `name` |
| 3 | Đối tượng nghiệm thu | Đối tượng nghiệm thu | `inspection_object` | Đối tượng nghiệm thu | `acc.inspection_object` | Giá trị của trường `inspection_object` |
| 4 | Cấp nghiệm thu | Cấp nghiệm thu | `acceptance_type` | Cấp nghiệm thu | `dict(acc._fields['acceptance_type']._description_selection(o.env))[acc.acceptance_type]` | Giá trị của trường `acceptance_type` |
| 5 | Bắt đầu | Bắt đầu | `start_datetime` | Thời gian bắt đầu | `str(acc.start_datetime)` | Giá trị của trường `start_datetime` |
| 6 | Kết thúc | Kết thúc | `end_datetime` | Thời gian kết thúc | `str(acc.end_datetime)` | Giá trị của trường `end_datetime` |
| 7 | Trạng thái | Trạng thái | `state` | Trạng thái hồ sơ | `dict(acc._fields['state']._description_selection(o.env))[acc.state]` | Giá trị của trường `state` |

#### So sánh các cách xuất

| Đặc điểm | In PDF | Xuất Excel | Xem trực tiếp trên màn hình |
|---|---|---|---|
| Cột | Hiển thị đầy đủ các cột trong mẫu in | Hiển thị đầy đủ các cột trong mẫu in | Hiển thị các cột theo cấu hình hiển thị |
| Điều kiện kiểm tra | Theo mẫu in `project_daily_log_report.xml` | Theo mẫu in `project_daily_log_report.xml` | Theo cấu hình hiển thị của mẫu |
| Định dạng số âm | Theo định dạng trong mẫu in | Theo định dạng trong mẫu in | Theo định dạng trên màn hình |

## 9. Ví dụ
Báo cáo Nhật ký thi công hiển thị thông tin chi tiết về điều kiện thời tiết, nhân sự, máy móc và các đối tượng nghiệm thu trong quá trình thi công.

#### Các loại báo cáo
Báo cáo này được hiển thị dưới các dạng:
*   Xem trực tiếp trên màn hình: Hiển thị nhanh các thông tin cơ bản về nhiệt độ, lượng mưa và danh sách nhân sự/máy móc.
*   In PDF: Cung cấp đầy đủ thông tin về đối tượng nghiệm thu, mã hồ sơ và các mốc thời gian bắt đầu, kết thúc.
*   Xuất Excel: Cung cấp đầy đủ thông tin tương tự bản in PDF để phục vụ việc tính toán và lưu trữ dữ liệu.

#### Cấu trúc báo cáo
Báo cáo được chia thành các phần chính:
*   Thông tin thời tiết: Hiển thị nhiệt độ và lượng mưa tích lũy.
*   Nhân sự và máy móc: Liệt kê danh sách nhân sự tham gia và máy móc thiết bị sử dụng tại công trường.
*   Đối tượng nghiệm thu: Chi tiết các hồ sơ nghiệm thu, vị trí thực hiện và cấp độ nghiệm thu.

#### Bảng cột


#### Ví dụ số liệu minh họa
Ví dụ về cách hiển thị dữ liệu trong báo cáo với các giá trị giả định.

| Nhiệt độ / Temp (°C): / # | Nhiệt độ / Temp (°C): / Rain Start | Lượng mưa / Rainfall: / Rain End | Rain Sum |
|---|---|---|---|
| 1 | 08:00 | 10:00 | 15.50 |
| 2 | 08:00 | 10:00 | 20.00 |

Phép tính kiểm tra:
15.50 + 4.50 = 20.00

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Nhiệt độ / Temp (°C): / # lấy từ đâu?
Lấy giá trị từ biến i trong vòng lặp. Nguồn: Số thứ tự (i). Xem mục 7.

#### Cột Nhiệt độ / Temp (°C): / Rain Start lấy từ đâu?
Lấy giá trị từ trường rain_start_char (rain) hoặc để trống. Nguồn: Thời điểm bắt đầu. Xem mục 7.

#### Cột Lượng mưa / Rainfall: / Rain End lấy từ đâu?
Lấy giá trị từ trường rain_end_char (rain) hoặc để trống. Nguồn: Thời điểm kết thúc. Xem mục 7.

#### Cột Rain Sum lấy từ đâu?
Lấy giá trị từ trường rain (rain) và định dạng số thập phân. Nguồn: Tổng lượng mưa (rain). Xem mục 7.

#### Cột # lấy từ đâu?
Lấy giá trị từ biến i trong vòng lặp. Nguồn: Số thứ tự (i). Xem mục 7.

#### Vì sao báo cáo không có dòng tổng?
Bên cạnh việc không có dòng tổng riêng, báo cáo Nhật ký thi công được sử dụng để ghi lại các hoạt động thi công hàng ngày, điều kiện thời tiết, nhân sự, máy móc và các nội dung nghiệm thu tại công trường.

#### Vì sao báo cáo thiếu dòng nào?
Báo cáo không có bộ lọc, in theo chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
