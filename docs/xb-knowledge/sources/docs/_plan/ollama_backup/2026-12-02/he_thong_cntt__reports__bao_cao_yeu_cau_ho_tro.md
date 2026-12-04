---
title: Báo cáo Yêu cầu hỗ trợ
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: xb_helpdesk:report.helpdesk.ticket
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Báo cáo Yêu cầu hỗ trợ

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Trung tâm Hỗ trợ → Báo cáo → xb_helpdesk.menu_helpdesk_analysis.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Yêu cầu hỗ trợ được sử dụng để quản lý và phân tích hiệu suất xử lý yêu cầu của bộ phận hỗ trợ kỹ thuật. Nhân viên vận hành và quản lý hệ thống sử dụng báo cáo này để theo dõi trạng thái xử lý, thời gian phản hồi và phân bổ công việc cho các thành viên trong nhóm. Dữ liệu báo cáo được tổng hợp từ các yêu cầu hỗ trợ trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Trung tâm Hỗ trợ → Báo cáo → xb_helpdesk.menu_helpdesk_analysis | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng bảng phân tích và đồ thị. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Front matter:
- Mức tin cậy: `[Code]`
- Bản cài: `[?]`
- Bản source: `[?]`
- Do_tin_cay: `Code (source [?])`

### Báo cáo Yêu cầu hỗ trợ

Truy cập báo cáo tại: Trung tâm Hỗ trợ → Báo cáo → Báo cáo Yêu cầu hỗ trợ.

#### Dữ liệu nào được đưa vào
Báo cáo lấy dữ liệu từ các chứng từ và điều kiện sau:
- Dữ liệu được lấy từ các yêu cầu hỗ trợ (Helpdesk Ticket).
- Các dòng dữ liệu bao gồm:
    - Số lượng yêu cầu đã hoàn thành (có ngày đóng).
    - Số lượng yêu cầu chưa hoàn thành (không có ngày đóng).
    - Số lượng yêu cầu chưa được phân công (không có người phụ trách).
- Các trường thông tin hiển thị bao gồm: ID, Người phụ trách, Nhóm, Loại yêu cầu, Mức độ ưu tiên, Tên yêu cầu, Khách hàng, Trạng thái, Ngày tạo, Ngày phân công, Ngày đóng, Công ty, Trạng thái Kanban, Thời gian xử lý, Thời gian giải quyết và Vòng đời yêu cầu.
- Dữ liệu được nhóm theo ID, Người phụ trách, Nhóm, Loại yêu cầu, Mức độ ưu tiên, Tên yêu cầu, Khách hàng, Trạng thái, Ngày tạo, Ngày phân công, Ngày đóng và Công ty.
- Các dòng dữ liệu không bị loại bỏ dựa trên điều kiện lọc cụ thể trong mã nguồn [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các yêu cầu hỗ trợ dựa trên dữ liệu từ hệ thống. Báo cáo được chia thành các cột thông tin chi tiết về trạng thái xử lý, người phụ trách và loại yêu cầu.

Các dòng dữ liệu được sắp xếp theo ID của yêu cầu. Dòng tổng không có trong cấu trúc báo cáo này [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tiêu đề | Title | `name` | [?] | [?] | [?] | [?] |
| Đội hỗ trợ | Helpdesk Team | `team_id` | [?] | [?] | [?] | [?] |
| Người sở hữu | Owner | `user_id` | [?] | [?] | [?] | [?] |
| Loại yêu cầu | Ticket Type | `ticket_type_id` | [?] | [?] | [?] | [?] |
| Giai đoạn | Stage | `stage_id` | [?] | [?] | [?] | [?] |
| Công ty | Company | `company_id` | [?] | [?] | [?] | [?] |
| Người yêu cầu | Partner | `partner_id` | [?] | [?] | [?] | [?] |
| Độ ưu tiên | Priority | `priority_level` | [?] | [?] | [?] | [?] |
| Ngày tạo | Create Date | `create_date` | [?] | [?] | [?] | [?] |
| Ngày giao | Assign Date | `assign_date` | [?] | [?] | [?] | [?] |
| Ngày đóng | Close Date | `close_date` | Ngày đóng yêu cầu hỗ trợ. | Lấy từ trường Ngày đóng (close_date). | Ngày đóng (close_date) | [Code] |
| Thời gian chờ Phân công (giờ) | Assigning Duration (hours) | `assign_duration` | Thời gian chờ phân công tính bằng giờ. | Lấy từ trường Thời gian chờ Phân công (giờ) (assign_duration). | Thời gian chờ Phân công (giờ) (assign_duration) | [Code] |
| Thời gian Xử lý (giờ) | Resolving Duration (hours) | `resolved_duration` | Thời gian xử lý yêu cầu hỗ trợ tính bằng giờ. | Lấy từ trường Thời gian Xử lý (giờ) (resolved_duration). | Thời gian Xử lý (giờ) (resolved_duration) | [Code] |
| Vòng đời của Yêu cầu Hỗ trợ (giờ) | Ticket Life (hours) | `ticket_life` | Tổng thời gian vòng đời của yêu cầu hỗ trợ tính bằng giờ. | Lấy từ trường Vòng đời của Yêu cầu Hỗ trợ (giờ) (ticket_life). | Vòng đời của Yêu cầu Hỗ trợ (giờ) (ticket_life) | [Code] |
| Trạng thái kanban | Kanban State | `state` | Trạng thái hiển thị trên giao diện Kanban. | Lấy từ trường Trạng thái kanban (state). | Trạng thái kanban (state) | [Code] |
| Hoàn thành | Done | `done` | [?] | Đếm số lượng bản ghi có ngày đóng (close_date) khác rỗng. | Số lượng hoàn thành (done) | [Code] |
| Chưa hoàn thành | Not Done | `not_done` | [?] | Đếm số lượng bản ghi có ngày đóng (close_date) là rỗng. | Số lượng chưa hoàn thành (not_done) | [Code] |
| Chưa phân công | Not Assign | `not_assign` | [?] | Đếm số lượng bản ghi có người sử dụng (user_id) là rỗng. | Số lượng chưa phân công (not_assign) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Tiêu đề | Đội hỗ trợ | Người sở hữu | Loại yêu cầu | Giai đoạn | Công ty | Người yêu cầu | Độ ưu tiên | Ngày tạo | Ngày giao | Ngày đóng | Thời gian chờ Phân công (giờ) | Thời gian Xử lý (giờ) | Vòng đời của Yêu cầu Hỗ trợ (giờ) | Trạng thái kanban | Hoàn thành | Chưa hoàn thành | Chưa phân công |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lỗi đăng nhập | Đội kỹ thuật | Nhân viên A | Phần mềm | Đang xử lý | Công ty X | Khách hàng B | Cao | 01/01/2024 | 01/01/2024 | 02/01/2024 | 0 | 24 | 24 | Đang xử lý | 1 | 0 | 0 |
| Lỗi giao diện | Đội nội dung | Nhân viên C | Thiết kế | Đã xong | Công ty X | Khách hàng D | Thấp | 02/01/2024 | 02/01/2024 | 02/01/2024 | 0 | 0 | 0 | Đã xong | 1 | 0 | 0 |
| Chưa phản hồi | Đội kỹ thuật | Nhân viên A | Phần mềm | Mới | Công ty X | Khách hàng E | Trung bình | 03/01/2024 | - | - | 0 | 0 | 0 | Mới | 0 | 1 | 1 |

Phép tính kiểm tra:
0 + 24 = 24 (Thời gian chờ Phân công (giờ) + Thời gian Xử lý (giờ) = Vòng đời của Yêu cầu Hỗ trợ (giờ))

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Trung tâm Hỗ trợ → Báo cáo → xb_helpdesk.menu_helpdesk_analysis | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Thời gian chờ Phân công (giờ) lấy từ đâu?
Lấy từ trường Thời gian chờ Phân công (giờ) (assign_duration). Nguồn: Thời gian chờ Phân công (giờ). Xem mục 7.

#### Cột Thời gian Xử lý (giờ) lấy từ đâu?
Lấy từ trường Thời gian Xử lý (giờ) (resolved_duration). Nguồn: Thời gian Xử lý (giờ). Xem mục 7.

#### Cột Vòng đời của Yêu cầu Hỗ trợ (giờ) lấy từ đâu?
Lấy từ trường Vòng đời của Yêu cầu Hỗ trợ (giờ) (ticket_life). Nguồn: Vòng đời của Yêu cầu Hỗ trợ (giờ). Xem mục 7.

#### Cột Hoàn thành lấy từ đâu?
Đếm số lượng bản ghi có ngày đóng (close_date) khác rỗng. Nguồn: Số lượng hoàn thành (done). Xem mục 7.

#### Cột Chưa hoàn thành lấy từ đâu?
Đếm số lượng bản ghi có ngày đóng (close_date) là rỗng. Nguồn: Số lượng chưa hoàn thành. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng. Người dùng sử dụng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
