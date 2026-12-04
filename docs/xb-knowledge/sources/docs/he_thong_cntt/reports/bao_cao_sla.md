---
title: Báo cáo SLA
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: xb_helpdesk:report.helpdesk.sla
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Báo cáo SLA

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Trung tâm Hỗ trợ → Báo cáo → xb_helpdesk.menu_helpdesk_sla_report.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo SLA dùng để theo dõi và phân tích trạng thái thực hiện cam kết mức độ dịch vụ của các yêu cầu hỗ trợ. Bộ phận quản lý hệ thống và đội ngũ hỗ trợ sử dụng báo cáo này để giám sát hiệu suất xử lý ticket. Dữ liệu báo cáo được tổng hợp từ các dòng cam kết dịch vụ trong chứng từ yêu cầu hỗ trợ.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Trung tâm Hỗ trợ → Báo cáo → xb_helpdesk.menu_helpdesk_sla_report | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng bảng phân tích và đồ thị. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu lấy từ các dòng trong bảng Dòng cam kết SLA (`helpdesk_sla_line`).
*   Dữ liệu được kết hợp với thông tin từ Phiếu hỗ trợ (`helpdesk_ticket`) để lấy thông tin về đội nhóm và công ty.
*   Hệ thống lấy các dòng có trạng thái của dòng cam kết SLA là: Đã đạt được, Đang thực hiện, và Thất bại.
*   Dữ liệu được nhóm theo ID của dòng cam kết SLA, ID của phiếu hỗ trợ, ID của đội nhóm, ngày tạo và ID của công ty.
*   Các dòng không thuộc các trạng thái trên hoặc không có liên kết với phiếu hỗ trợ sẽ không được tính vào các cột trạng thái cụ thể.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các dòng cam kết mức độ dịch vụ (SLA) gắn với các yêu cầu hỗ trợ. Dữ liệu được nhóm và hiển thị theo từng ID của dòng cam kết (`sla_line.id`) và ID của yêu cầu (`sla_line.ticket_id`).

Báo cáo chia thành các cột hiển thị trạng thái của từng dòng cam kết bao gồm:
- Đã đạt (Số lượng dòng có trạng thái là 'reached')
- Đang thực hiện (Số lượng dòng có trạng thái là 'ongoing')
- Thất bại (Số lượng dòng có trạng thái là 'failed')

Các dòng dữ liệu được sắp xếp theo ID của dòng cam kết, ID của yêu cầu, ID nhóm, ngày tạo và ID công ty. Dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Đội hỗ trợ | Helpdesk Team | `team_id` | Đội hỗ trợ xử lý yêu cầu. | Lấy từ trường team_id của bảng helpdesk_ticket. | Đội hỗ trợ (team_id) | [Code] |
| Yêu cầu Hỗ trợ | Ticket Id | `ticket_id` | Định danh yêu cầu hỗ trợ. | Lấy từ trường ticket_id của bảng helpdesk_ticket. | Yêu cầu Hỗ trợ (ticket_id) | [Code] |
| Chính sách SLA | SLA Policies | `sla_id` | Chính sách SLA áp dụng cho yêu cầu. | Lấy từ trường sla_id của bảng helpdesk_sla_line. | Chính sách SLA (sla_id) | [Code] |
| Đạt được SLA | SLA Reached | `sla_reached` | Số lượng yêu cầu đạt chuẩn SLA. | Đếm số dòng có trạng thái reached trong bảng helpdesk_sla_line. | Đạt được SLA (sla_reached) | [Code] |
| Đang diễn ra SLA | SLA Ongoing | `sla_ongoing` | Số lượng yêu cầu hỗ trợ đang trong thời hạn cam kết mức độ dịch vụ | Tính dựa trên trường Đang diễn ra SLA | Số lượng yêu cầu hỗ trợ đang trong thời hạn cam kết mức độ dịch vụ (Đang diễn ra SLA) | [?] |
| Thất bại SLA | SLA Failed | `sla_failed` | [?] | Đếm số lượng dòng SLA có trạng thái failed. | Số lượng Thất bại SLA (sla_failed) | [Code] |
| Ngày tạo | Create Date | `create_date` | [?] | Lấy từ trường ngày tạo của phiếu hỗ trợ. | Ngày tạo (create_date) | [Code] |
| Công ty | Company | `company_id` | [?] | Lấy từ trường công ty của phiếu hỗ trợ. | Công ty (company_id) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Số dư đầu kỳ: Không có.
Số dư cuối kỳ: Không có.

## 9. Ví dụ
Báo cáo SLA cung cấp thông tin về việc thực hiện các cam kết mức độ dịch vụ (SLA) cho các yêu cầu hỗ trợ. Báo cáo cho phép phân tích hiệu suất của các đội hỗ trợ dựa trên các chính sách SLA khác nhau.

#### Cách xem báo cáo
Truy cập vào menu Trung tâm Hỗ trợ → Báo cáo → Báo cáo SLA.

#### Các bộ lọc
Báo cáo hỗ trợ các bộ lọc sau:
- Đội hỗ trợ: Lọc dữ liệu theo đội chịu trách nhiệm xử lý yêu cầu.
- Chính sách SLA: Lọc dữ liệu theo các chính sách cam kết dịch vụ cụ thể.
- Thời gian: Lọc dữ liệu theo khoảng thời gian phát sinh yêu cầu.
- Trạng thái: Lọc dữ liệu theo trạng thái của các dòng SLA.

Các bộ lọc này ảnh hưởng đến:
- Đầu kỳ: Không thay đổi.
- Dòng phát sinh: Chỉ hiển thị các dòng thuộc phạm vi lọc.
- Dòng tổng: Tổng hợp dữ liệu dựa trên các điều kiện lọc.
- Cuối kỳ: Không thay đổi.
- Cột hiển thị: Hiển thị các cột tương ứng với dữ liệu đã lọc.

#### Bảng dữ liệu
Báo cáo hiển thị các thông tin sau:



#### Ví dụ số liệu minh họa
Ví dụ về dữ liệu báo cáo cho một đội hỗ trợ với các chính sách SLA khác nhau:

| Đội hỗ trợ | Yêu cầu Hỗ trợ | Chính sách SLA | Đạt được SLA | Đang diễn ra SLA | Thất bại SLA | Ngày tạo | Công ty |
|---|---|---|---|---|---|---|---|
| Đội A | TK-001 | SLA-01 | 1 | 0 | 0 | 2023-10-01 | Co.A |
| Đội A | TK-002 | SLA-01 | 0 | 1 | 0 | 2023-10-02 | Co.A |
| Đội B | TK-003 | SLA-02 | 0 | 0 | 1 | 2023-10-03 | Co.B |

Phép tính kiểm tra:
1 + 0 + 0 = 1 (Đạt được SLA)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Trung tâm Hỗ trợ → Báo cáo → xb_helpdesk.menu_helpdesk_sla_report | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Đạt được SLA lấy từ đâu?
Đếm số dòng có trạng thái reached trong bảng helpdesk_sla_line. Nguồn: Đạt được SLA. Xem mục 7.

#### Cột Đang diễn ra SLA lấy từ đâu?
Tính dựa trên trường Đang diễn ra SLA. Nguồn: Số lượng yêu cầu hỗ trợ đang trong thời hạn cam kết mức độ dịch vụ (Đang diễn ra SLA). Xem mục 7.

#### Cột Thất bại SLA lấy từ đâu?
Đếm số lượng dòng SLA có trạng thái failed. Nguồn: Số lượng Thất bại SLA. Xem mục 7.

#### Cột Đội hỗ trợ lấy từ đâu?
Lấy từ trường team_id của bảng helpdesk_ticket. Nguồn: Đội hỗ trợ. Xem mục 7.

#### Cột Yêu cầu Hỗ trợ lấy từ đâu?
Lấy từ trường ticket_id của bảng helpdesk_ticket. Nguồn: Yêu cầu Hỗ trợ. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng và không có dòng số dư đầu kỳ hoặc cuối kỳ.

#### Vì sao báo cáo thiếu dòng số dư?
Hệ thống không hiển thị dòng số dư đầu kỳ và số dư cuối kỳ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
