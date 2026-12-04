---
title: Print Meeting Minutes
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: print_meeting_minutes:report_meeting_minutes
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Print Meeting Minutes

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để in biên bản cuộc họp, phục vụ cho việc lưu trữ và theo dõi nội dung các buổi họp trong dự án. Người dùng sử dụng báo cáo này để tổng hợp thông tin từ các sự kiện lịch trình, lấy dữ liệu từ các sự kiện lịch trình đã được ghi nhận trên hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   In từ chứng từ sự kiện lịch.
*   Vòng lặp qua danh sách đối tác tham gia để sinh dòng cho mục Người tham dự.
*   Các dòng hiển thị bao gồm: Ngày họp, Địa điểm, Người trình bày, Người tham dự, Chủ đề nghị sự, Thảo luận, Các mục hành động và Kết luận.
*   Các dòng hiển thị bổ sung từ mẫu in của dự án bao gồm: Dự án, Tài khoản phân tích, Đơn hàng, Bảng chi phí công việc và Dòng chi phí công việc.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu
Báo cáo bao gồm các hàng tiêu đề và các ô gộp thông tin cơ bản của cuộc họp. Các thông tin hiển thị bao gồm:
- Ngày họp
- Địa điểm họp
- Người trình bày
- Người điều phối
- Người ghi biên bản
- Người giữ thời gian

Phần thân
Phần thân báo cáo hiển thị nội dung chi tiết của cuộc họp, bao gồm:
- Danh sách người tham dự (hiển thị theo thứ tự của danh sách đối tác liên quan)
- Chủ đề nghị sự
- Nội dung thảo luận
- Các mục hành động
- Kết luận

Ngoài ra, báo cáo còn hiển thị các thông tin liên quan đến dự án và chi phí bao gồm:
- Dự án
- Tài khoản phân tích
- Lệnh sản xuất
- Bảng chi phí công việc
- Dòng chi phí công việc

Phần cuối
Chưa xác định [?]

Thứ tự dòng
Các dòng trong báo cáo được sắp xếp theo thứ tự của chứng từ được chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Meeting Date | - | `doc.start_date` | Cho biết ngày họp. | Lấy từ trường Ngày bắt đầu (start_date). | Ngày họp (doc.start_date) | [Code] |
| Meeting Location | - | `doc.location` | Cho biết địa điểm họp. | Lấy từ trường Địa điểm (location). | Địa điểm họp (doc.location) | [Code] |
| Presenter | - | `doc.presenter_id` | Cho biết người trình bày. | Lấy từ trường Người trình bày (presenter_id). | Người trình bày (doc.presenter_id) | [Code] |
| (trường) | - | `line_index+1` | Cho biết số thứ tự của thành viên tham dự. | Tính bằng cách lấy chỉ số dòng cộng 1. | Số thứ tự (line_index+1) | [Code] |
| (trường) | - | `line.name` | Cho biết tên của dòng. | Lấy từ trường line.name. | Tên dòng (line.name) | [Code] |
| (trường) | - | `doc.agenda_topic` | Cho biết chủ đề của cuộc họp. | Lấy từ trường doc.agenda_topic. | Chủ đề cuộc họp (doc.agenda_topic) | [Code] |
| (trường) | - | `doc.description` | Cho biết nội dung thảo luận. | Lấy từ trường doc.description. | Nội dung thảo luận (doc.description) | [Code] |
| (trường) | - | `doc.action_items` | Cho biết các mục hành động. | Lấy từ trường doc.action_items. | Các mục hành động (doc.action_items) | [Code] |
| Project | - | `doc.project_id.name` | Cho biết tên dự án. | Lấy từ trường tên dự án (doc.project_id.name). | Tên dự án (doc.project_id.name) | [Code] |
| Analytic Account | - | `doc.analytic_id.name` | Cho biết tài khoản phân tích. | Lấy từ trường tài khoản phân tích (doc.analytic_id.name). | Tài khoản phân tích (doc.analytic_id.name) | [Code] |
| Job Order | - | `doc.task_id.name` | Cho biết tên đơn đặt hàng. | Lấy từ trường tên đơn đặt hàng (doc.task_id.name). | Tên đơn đặt hàng (doc.task_id.name) | [Code] |
| Job Cost Sheet | - | `doc.costsheet_id.number` | Cho biết số của bảng giá thành. | Lấy từ trường số của bảng giá thành (doc.costsheet_id.number). | Số của bảng giá thành (doc.costsheet_id.number) | [Code] |
| Job Cost Sheet Line | - | `doc.costsheet_line_id` | Cho biết dòng chi phí công việc. | Lấy từ trường costsheet_line_id. | Dòng chi phí công việc (costsheet_line_id) | [Code] |
| (trường) | - | `doc.name` | Cho biết tên của biên bản họp. | Lấy từ trường name. | Tên của biên bản họp (name) | [Code] |
| (trường) | - | `doc.start` | Cho biết thời gian bắt đầu. | Lấy từ trường start. | Thời gian bắt đầu (start) | [Code] |
| (trường) | - | `doc.user_id` | Cho biết người sử dụng. | Lấy từ trường user_id. | Người sử dụng (user_id) | [Code] |
| (trường) | - | `doc.facilitator` | Người điều phối cuộc họp. | Lấy từ trường facilitator (doc.facilitator). | Người điều phối (doc.facilitator) | [Code] |
| (trường) | - | `doc.note_taker` | Người ghi chép. | Lấy từ trường note_taker (doc.note_taker). | Người ghi chép (doc.note_taker) | [Code] |
| (trường) | - | `doc.time_keeper` | Người giữ thời gian. | Lấy từ trường time_keeper (doc.time_keeper). | Người giữ thời gian (doc.time_keeper) | [Code] |
| (trường) | - | `doc.conclusion` | Kết luận cuộc họp. | Lấy từ trường conclusion (doc.conclusion). | Kết luận (doc.conclusion) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Meeting Date | Meeting Location | Presenter | (trường) | (trường) | Project | Analytic Account |
|---|---|---|---|---|---|---|
| 2023-10-01 | Phòng họp A | Nguyễn Văn A | 1 | Thành viên 1 | Dự án X | Tài khoản 01 |
| 2023-10-01 | Phòng họp A | Nguyễn Văn A | 2 | Thành viên 2 | Dự án X | Tài khoản 01 |
| 2023-10-02 | Phòng họp B | Trần Thị B | 1 | Thành viên 3 | Dự án Y | Tài khoản 02 |

Kiểm tra phép tính:
1 + 1 = 2

> **Lưu ý:** Các số liệu trên là số liệu minh họa để mô tả cách hiển thị dữ liệu trên báo cáo.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Meeting Date lấy từ đâu?
Lấy từ trường Ngày bắt đầu (start_date). Nguồn: Ngày họp. Xem mục 7.

#### Cột Meeting Location lấy từ đâu?
Lấy từ trường Địa điểm (location). Nguồn: Địa điểm họp. Xem mục 7.

#### Cột Presenter lấy từ đâu?
Lấy từ trường Người trình bày (presenter_id). Nguồn: Người trình bày. Xem mục 7.

#### Cột (trường) lấy từ đâu?
Tính bằng cách lấy chỉ số dòng cộng 1. Nguồn: Số thứ tự. Xem mục 7.

#### Cột (trường) lấy từ đâu?
Lấy từ trường line.name. Nguồn: Tên dòng. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
