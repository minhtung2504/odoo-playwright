---
title: Nhật ký thi công
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: xb_project_daily_log:report_project_daily_log
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Nhật ký thi công

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Nhật ký thi công được sử dụng để ghi lại diễn biến thi công hàng ngày tại công trường, phục vụ cho việc giám sát và quản lý tiến độ dự án. Báo cáo này dành cho kỹ sư hiện trường, cán bộ giám sát và quản lý dự án sử dụng. Dữ liệu được lấy từ các chứng từ Nhật ký thi công trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu template_project_daily_log.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo Nhật ký thi công được in từ chứng từ Nhật ký thi công.
Mỗi chứng từ được chọn sẽ sinh ra các dòng dữ liệu dựa trên các vòng lặp:
- Vòng lặp dữ liệu mưa (rain_line_ids)
- Vòng lặp dữ liệu nhân sự (personnel_line_ids)
- Vòng lặp dữ liệu máy móc thiết bị (equipment_line_ids)
- Vòng lặp dữ liệu nghiệm thu vật liệu (material_acceptance_ids)
- Vòng lặp dữ liệu nghiệm thu công việc (work_acceptance_ids)

Các phần nội dung trong mẫu in được ẩn hoặc hiện dựa trên các điều kiện sau:
- Điều kiện in phần Nhiệt độ và Lượng mưa
- Điều kiện in phần Nhân sự và Máy móc
- Điều kiện in phần Nội dung công việc thực hiện
- Điều kiện in phần Nội dung nghiệm thu
- Điều kiện in phần Sự cố và Vấn đề
- Điều kiện in phần Kiến nghị
- Điều kiện in phần Giải quyết

Các dòng con được lọc theo các điều kiện sau:
- Dòng dữ liệu mưa được lọc theo các trường trong `rain_line_ids`
- Dòng dữ liệu nhân sự được lọc theo các trường trong `personnel_line_ids`
- Dòng dữ liệu máy móc thiết bị được lọc theo các trường trong `equipment_line_ids`
- Dòng dữ liệu nghiệm thu vật liệu được lọc theo các trường trong `material_acceptance_ids`
- Dòng dữ liệu nghiệm thu công việc được lọc theo các trường trong `work_acceptance_ids`

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm các hàng tiêu đề và các ô gộp để định danh thông tin chung như Dự án, Tư vấn giám sát, Ngày báo cáo, Nhà thầu thi công và các thông tin về điều kiện thi công.

Phần thân của báo cáo bao gồm các nhóm dữ liệu sau:
- Nhóm Nhiệt độ và Lượng mưa: hiển thị các thông số về điều kiện thời tiết.
- Nhóm Nhân sự và Máy móc: hiển thị danh sách nhân sự và thiết bị tham gia thi công.
- Nhóm Nội dung công việc thực hiện: hiển thị các nội dung công việc và kết quả nghiệm thu.
- Nhóm Sự cố và Vấn đề: hiển thị các sự cố phát sinh, biện pháp khắc phục và kiến nghị.
- Nhóm Giải quyết: hiển thị ý kiến giải quyết của các bên liên quan.

Các dòng trong báo cáo được sắp xếp theo thứ tự chứng từ được chọn.

Báo cáo bao gồm 6 nhóm tiêu đề gộp và các nhóm dòng dữ liệu tương ứng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Nhiệt độ / Temp (°C): / # | - | `i` | Số thứ tự của dòng dữ liệu nhiệt độ và lượng mưa. | Lấy giá trị từ biến i trong vòng lặp. | Số thứ tự (i) | [Code] |
| Nhiệt độ / Temp (°C): / Rain Start | - | `rain.rain_start_char or ''` | Thời điểm bắt đầu ghi nhận nhiệt độ hoặc lượng mưa. | Lấy giá trị từ trường rain_start_char (rain) hoặc để trống. | Thời điểm bắt đầu (rain.rain_start_char) | [Code] |
| Lượng mưa / Rainfall: / Rain End | - | `rain.rain_end_char or ''` | Thời điểm kết thúc ghi nhận nhiệt độ hoặc lượng mưa. | Lấy giá trị từ trường rain_end_char (rain) hoặc để trống. | Thời điểm kết thúc (rain.rain_end_char) | [Code] |
| Rain Sum | - | `("{:.2f` | Tổng lượng mưa tích lũy. | Lấy giá trị từ biểu thức định dạng số thập phân. | Tổng lượng mưa (rain.sum) | [Code] |
| # | - | `i` | Số thứ tự của dòng trong bảng nhân sự và máy móc. | Lấy giá trị từ biến đếm i trong vòng lặp. | Số thứ tự (i) | [Code] |
| Chức vụ / Position | - | `person.position_name or ''` | Chức vụ của nhân sự làm việc tại công trình. | Lấy giá trị từ trường position_name của dòng nhân sự. | Chức vụ (person.position_name) | [Code] |
| Số lượng | - | `person.quantity or ''` | Số lượng nhân sự hoặc máy móc. | Lấy giá trị từ trường quantity của dòng nhân sự hoặc máy móc. | Số lượng (person.quantity hoặc equip.quantity) | [Code] |
| # | - | `i` | Số lượng nhật ký thi công | Lấy giá trị từ trường Nhật ký thi công (i) | Số lượng nhật ký thi công (Nhận) | [?] |
| Máy móc thiết bị | - | `equip.equipment_name or ''` | Cho biết tên máy móc thiết bị. | Lấy từ trường tên máy móc thiết bị (equip.equipment_name). | Tên máy móc thiết bị (equip.equipment_name) | [Code] |
| Số lượng | - | `equip.quantity or ''` | Cho biết số lượng máy móc thiết bị. | Lấy từ trường số lượng (equip.quantity). | Số lượng máy móc thiết bị (equip.quantity) | [Code] |
| # | - | `i` | Cho biết số thứ tự. | Lấy từ biến vòng lặp i. | Số thứ tự (i) | [Code] |
| Đối tượng nghiệm thu | - | `acc.acceptance_subject or ''` | Cho biết đối tượng nghiệm thu. | Lấy từ trường đối tượng nghiệm thu (acc.acceptance_subject). | Đối tượng nghiệm thu (acc.acceptance_subject) | [Code] |
| Vị trí nghiệm thu | - | `acc.acceptance_location or ''` | Cho biết vị trí thực hiện nghiệm thu. | Lấy giá trị từ trường Vị trí nghiệm thu (acceptance_location). | Vị trí nghiệm thu (acceptance_location) | [Code] |
| Stt | - | `i` | Cho biết số thứ tự của dòng dữ liệu. | Tính dựa trên chỉ số của vòng lặp i. | Số thứ tự (i) | [Code] |
| Số hồ sơ | - | `acc.name or ''` | Cho biết số hồ sơ của việc nghiệm thu. | Lấy giá trị từ trường Số hồ sơ (name). | Số hồ sơ (name) | [Code] |
| Hạng mục | - | `acc.wbs_id.name or ''` | Cho biết hạng mục công việc. | Lấy giá trị từ trường Hạng mục (wbs_id.name). | Hạng mục (wbs_id.name) | [Code] |
| Bắt đầu | - | `str(acc.start_datetime or '')` | [?] | [?] | [?] | [?] |
| Kết thúc | - | `str(acc.end_datetime or '')` | [?] | [?] | [?] | [?] |
| Trạng thái | - | `dict(acc._fields['state']._description_selection(o.env))[acc.state]` | [?] | [?] | [?] | [?] |
| Stt | - | `i` | [?] | [?] | [?] | [?] |
| Mã hồ sơ | - | `acc.name or ''` | Cho biết mã hồ sơ của đối tượng nghiệm thu. | Lấy từ trường tên của đối tượng nghiệm thu (acc.name). | Mã hồ sơ (acc.name) | [Code] |
| Đối tượng nghiệm thu | - | `acc.inspection_object or ''` | Cho biết đối tượng nghiệm thu. | Lấy từ trường đối tượng nghiệm thu (acc.inspection_object). | Đối tượng nghiệm thu (acc.inspection_object) | [Code] |
| Cấp nghiệm thu | - | `dict(acc._fields['acceptance_type']._description_selection(o.env))[acc.acceptance_type]` | Cho biết cấp độ nghiệm thu. | Lấy từ trường loại nghiệm thu (acc.acceptance_type) và chuyển đổi thành nhãn hiển thị. | Cấp nghiệm thu (acc.acceptance_type) | [Code] |
| Bắt đầu | - | `str(acc.start_datetime or '')` | Cho biết thời điểm bắt đầu. | Lấy từ trường thời gian bắt đầu (acc.start_datetime) và chuyển thành chuỗi. | Bắt đầu (acc.start__datetime) | [Code] |
| Kết thúc | - | `str(acc.end_datetime or '')` | Cho biết thời điểm kết thúc của dòng dữ liệu. | Lấy giá trị từ trường end_datetime của dòng dữ liệu. | Thời điểm kết thúc (end_datetime) | [Code] |
| Trạng thái | - | `dict(acc._fields['state']._description_selection(o.env))[acc.state]` | Cho biết trạng thái hiện tại của dòng dữ liệu. | Lấy giá trị từ trường state của dòng dữ liệu và chuyển đổi thành nhãn hiển thị. | Trạng thái (state) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo Nhật ký thi công được sử dụng để ghi lại các thông tin diễn biến thi công hàng ngày, bao gồm điều kiện thời tiết, nhân sự, máy móc, nội dung công việc và các sự cố phát sinh tại công trường.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ

Báo cáo in không có dòng tổng riêng.

#### Bảng cột

| Cột | Tiêu đề | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
|---|---|---|---|---|---|---|
| 1 | Nhiệt độ / Temp (°C): / # | # | `i` | Số thứ tự | Số thứ tự trong vòng lặp | `i` |
| 2 | Nhiệt độ / Temp (°C): / Rain Start | Rain Start | `rain_start_char` | Thời điểm bắt đầu mưa | Lấy từ trường **Bắt đầu mưa** | `rain.rain_start_char` |
| 4 | Lượng mưa / Rainfall: / Rain End | Rain End | `rain_end_char` | Thời điểm kết thúc mưa | Lấy từ trường **Kết thúc mưa** | `rain.rain_end_char` |
| 6 | Rain Sum | `("{:.2f` | `rain_sum` | Tổng lượng mưa | Lấy từ trường **Tổng lượng mưa** | `rain.rain_sum` |
| 1 | # | # | `i` | Số thứ tự | Số thứ tự trong vòng lặp | `i` |
| 2 | Chức vụ / Position | Position | `position_name` | Tên chức vụ | Lấy từ trường **Tên chức vụ** | `person.position_name` |
| 6 | Số lượng | `person.quantity` | `quantity` | Số lượng nhân sự | Lấy từ trường **Số lượng** | `person.quantity` |
| 1 | # | # | `i` | Số thứ tự | Số thứ tự trong vòng lặp | `i` |
| 2 | Máy móc thiết bị | `equipment_name` | `equipment_name` | Tên máy móc | Lấy từ trường **Tên máy móc thiết bị** | `equip.equipment_name` |
| 6 | Số lượng | `equip.quantity` | `quantity` | Số lượng máy móc | Lấy từ trường **Số lượng** | `equip.quantity` |
| 1 | # | # | `i` | Số thứ tự | Số thứ tự trong vòng lặp | `i` |
| 2 | Đối tượng nghiệm thu | `acceptance_subject` | `acceptance_subject` | Đối tượng nghiệm thu | Lấy từ trường **Đối tượng nghiệm thu** | `acc.acceptance_subject` |
| 5 | Vị trí nghiệm thu | `acceptance_location` | `acceptance_location` | Vị trí nghiệm thu | Lấy từ trường **Vị trí nghiệm thu** | `acc.acceptance_location` |
| 1 | Stt | `i` | `i` | Số thứ tự | Số thứ tự trong vòng lặp | `i` |
| 2 | Số hồ sơ | `acc.name` | `name` | Số hồ sơ | Lấy từ trường **Số hồ sơ** | `acc.name` |
| 3 | Hạng mục | `acc.wbs_id.name` | `wbs_id.name` | Hạng mục | Lấy từ trường **Tên hạng mục** | `acc.wbs_id.name` |
| 4 | Bắt đầu | `str(acc.start_datetime)` | `start_datetime` | Thời điểm bắt đầu | Lấy từ trường **Bắt đầu** | `acc.start_datetime` |
| 5 | Kết thúc | `str(acc.end_datetime)` | `end_datetime` | Thời điểm kết thúc | Lấy từ trường **Kết thúc** | `acc.end_datetime` |
| 6 | Trạng thái | `acc.state` | `state` | Trạng thái | Lấy từ trường **Trạng thái** | `acc.state` |
| 1 | Stt | `i` | `i` | Số thứ tự | Số thứ tự trong vòng lặp | `i` |
| 2 | Mã hồ sơ | `acc.name` | `name` | Mã hồ sơ | Lấy từ trường **Mã hồ sơ** | `acc.name` |
| 3 | Đối tượng nghiệm thu | `acc.inspection_object` | `inspection_object` | Đối tượng nghiệm thu | Lấy từ trường **Đối tượng nghiệm thu** | `acc.inspection_object` |
| 4 | Cấp nghiệm thu | `acc.acceptance_type` | `acceptance_type` | Cấp nghiệm thu | Lấy từ trường **Cấp nghiệm thu** | `acc.acceptance_type` |
| 5 | Bắt đầu | `str(acc.start_datetime)` | `start_datetime` | Thời điểm bắt đầu | Lấy từ trường **Bắt đầu** | `acc.start_datetime` |
| 6 | Kết thúc | `str(acc.end_datetime)` | `end_datetime` | Thời điểm kết thúc | Lấy từ trường **Kết thúc** | `acc.end_datetime` |
| 7 | Trạng thái | `acc.state` | `state` | Trạng thái | Lấy từ trường **Trạng thái** | `acc.state` |

#### So sánh các cách xuất

| Cách xuất | Cột | Điều kiện kiểm tra | Định dạng số âm |
|---|---|---|---|
| In PDF | Giống như trên màn hình | Không có | Không có |
| Xuất Excel | Giống như trên màn hình | Không có | Không có |
| Xem trực tiếp trên màn hình | Giống như trên màn hình | Không có | Không có |

## 9. Ví dụ
Báo cáo Nhật ký thi công hiển thị thông tin chi tiết về điều kiện thời tiết, nhân sự, máy móc và các đối tượng nghiệm thu tại công trình.

#### Cấu trúc báo cáo

Báo cáo bao gồm các nhóm thông tin sau:

Thông tin thời tiết và lượng mưa
*   Nhiệt độ / Temp (°C): / #: Hiển thị số thứ tự của dòng dữ liệu nhiệt độ và lượng mưa.
*   Nhiệt độ / Temp (°C): / Rain Start: Hiển thị thời điểm bắt đầu ghi nhận nhiệt độ hoặc lượng mưa.
*   Lượng mưa / Rainfall: / Rain End: Hiển thị thời điểm kết thúc ghi nhận nhiệt độ hoặc lượng mưa.
*   Rain Sum: Hiển thị tổng lượng mưa tích lũy.

Nhân sự và máy móc thiết bị
*   #: Số thứ tự của dòng trong bảng nhân sự và máy móc.
*   Chức vụ / Position: Chức vụ của nhân sự làm việc tại công trình.
*   Số lượng: Số lượng nhân sự hoặc máy móc.
*   Máy móc thiết bị: Tên máy móc thiết bị.
*   Số lượng: Số lượng máy móc thiết bị.
*   #: Số thứ tự.

Đối tượng nghiệm thu
*   Đối tượng nghiệm thu: Đối tượng nghiệm thu.
*   Vị trí nghiệm thu: Vị trí thực hiện nghiệm thu.
*   Stt: Số thứ tự của dòng dữ liệu.
*   Số hồ sơ: Số hồ sơ của việc nghiệm thu.
*   Hạng mục: Hạng mục công việc.
*   Bắt đầu: Chưa xác định [?].
*   Kết thúc: Chưa xác định [?].
*   Trạng thái: Chưa xác định [?].
*   Stt: Chưa xác định [?].

Chi tiết đối tượng nghiệm thu
*   Mã hồ sơ: Mã hồ sơ của đối tượng nghiệm thu.
*   Đối tượng nghiệm thu: Đối tượng nghiệm thu.
*   Cấp nghiệm thu: Cấp độ nghiệm thu.
*   Bắt đầu: Chưa xác định [?].

#### Bảng cột



#### Ví dụ

Ví dụ số liệu minh họa cho các dòng dữ liệu trong báo cáo.

| Nhiệt độ / Temp (°C): / # | Nhiệt độ / Temp (°C): / Rain Start | Lượng mưa / Rainfall: / Rain End | Rain Sum |
|---|---|---|---|
| 1 | 08:00 | 09:00 | 10.50 |
| 2 | 08:00 | 09:00 | 15.00 |

1 + 1 = 2

| # | Chức vụ / Position | Số lượng | Máy móc thiết bị | Số lượng |
|---|---|---|---|---|
| 1 | Kỹ sư | 2 | Máy xúc | 1 |
| 2 | Công nhân | 5 | Xe tải | 2 |

1 + 1 = 2

| Đối tượng nghiệm thu | Vị trí nghiệm thu | Stt | Số hồ sơ | Hạng mục |
|---|---|---|---|---|
| Móng | Khu vực A | 1 | HS001 | Đào móng |
| Cột | Khu vực B | 2 | HS002 | Đổ bê tông |

1 + 1 = 2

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
Lấy giá trị từ biểu thức định dạng số thập phân. Nguồn: Tổng lượng mưa. Xem mục 7.

#### Cột # lấy từ đâu?
Lấy giá trị từ biến đếm i trong vòng lặp. Nguồn: Số thứ tự (i). Xem mục 7.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng vì báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo thiếu dòng tổng và số dư?
Báo cáo Nhật ký thi công không có dòng tổng riêng.

#### Vì sao báo cáo hiển thị thông tin nhân sự?
Báo cáo hiển thị thông tin nhân sự từ trường Số lượng và Tên chức vụ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
