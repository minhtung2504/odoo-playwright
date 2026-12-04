---
title: Báo cáo SLA
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: xb_helpdesk:report.helpdesk.sla
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Báo cáo SLA

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Trung tâm Hỗ trợ → Báo cáo → xb_helpdesk.menu_helpdesk_sla_report.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo SLA dùng để theo dõi và phân tích trạng thái cam kết mức độ dịch vụ của các yêu cầu hỗ trợ. Bộ phận quản trị hệ thống và đội ngũ hỗ trợ sử dụng báo cáo này để giám sát hiệu suất xử lý ticket. Dữ liệu báo cáo được tổng hợp từ các dòng cam kết dịch vụ trong chứng từ yêu cầu hỗ trợ.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Trung tâm Hỗ trợ → Báo cáo → xb_helpdesk.menu_helpdesk_sla_report | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích và bảng xoay (Pivot). Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu lấy từ các dòng trong bảng Dòng cam kết SLA (`helpdesk_sla_line`).
*   Dữ liệu được kết nối với Yêu cầu hỗ trợ (`helpdesk_ticket`) để lấy thông tin về nhóm và công ty.
*   Hệ thống lấy các dòng có trạng thái của dòng cam kết SLA là Đã đạt được, Đang thực hiện, hoặc Thất bại.
*   Dữ liệu được nhóm theo ID của dòng cam kết SLA, ID của yêu cầu hỗ trợ, ID của nhóm, ngày tạo và ID của công ty.
*   Các dòng không thuộc các trạng thái Đã đạt được, Đang thực hiện, hoặc Thất bại sẽ không được tính vào các cột thống kê số lượng.
*   Dữ liệu hiển thị bao gồm số lượng của từng trạng thái, ID của dòng cam kết SLA, ID của yêu cầu hỗ trợ, ID của nhóm, ID của công ty và ngày tạo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị các thông tin về trạng thái của các dòng cam kết mức độ dịch vụ (SLA) gắn với các yêu cầu hỗ trợ.

Báo cáo được chia thành các nhóm trạng thái chính bao gồm:
*   Đã đạt (Reached): Số lượng dòng SLA có trạng thái đã đạt.
*   Đang thực hiện (Ongoing): Số lượng dòng SLA đang trong quá trình xử lý.
*   Thất bại (Failed): Số lượng dòng SLA không đáp ứng được cam kết.

Dữ liệu được nhóm và sắp xếp theo:
*   ID của dòng SLA: Để định danh duy nhất từng bản ghi cam kết.
*   ID của yêu cầu hỗ trợ: Để liên kết với nội dung yêu cầu cụ thể.
*   Nhóm hỗ trợ: Để phân loại theo đơn vị quản lý.
*   Công ty: Để phân loại theo pháp nhân.
*   Ngày tạo: Để theo dõi tiến độ theo thời gian.

Các dòng tổng được hiển thị dựa trên việc nhóm theo ID của dòng SLA và ID của yêu cầu hỗ trợ.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Đội hỗ trợ | Helpdesk Team | `team_id` | [?] | [?] | [?] | [?] |
| Yêu cầu Hỗ trợ | Ticket Id | `ticket_id` | [?] | [?] | [?] | [?] |
| Chính sách SLA | SLA Policies | `sla_id` | [?] | [?] | [?] | [?] |
| Đạt được SLA | SLA Reached | `sla_reached` | [?] | [?] | [?] | [?] |
| Đang diễn ra SLA | SLA Ongoing | `sla_ongoing` | [?] | [?] | [?] | [?] |
| Thất bại SLA | SLA Failed | `sla_failed` | Số lượng dòng SLA có trạng thái thất bại. | Đếm số lượng dòng SLA có trạng thái là failed. | Số lượng thất bại SLA (sla_failed) | [Code] |
| Ngày tạo | Create Date | `create_date` | Ngày tạo của phiếu hỗ trợ. | Lấy từ trường Ngày tạo (create_date) của phiếu hỗ trợ. | Ngày tạo (create_date) | [Code] |
| Công ty | Company | `company_id` | [?] | Lấy từ trường Công ty (company_id) của phiếu hỗ trợ. | Công ty (company_id) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
| Đội hỗ trợ | Yêu cầu Hỗ trợ | Chính sách SLA | Đạt được SLA | Đang diễn ra SLA | Thất bại SLA | Ngày tạo | Công ty |
|---|---|---|---|---|---|---|---|
| Đội kỹ thuật | TK-001 | Chính sách A | 1 | 0 | 0 | 01/01/2024 | Công ty A |
| Đội kỹ thuật | TK-002 | Chính sách B | 0 | 1 | 0 | 02/01/2024 | Công ty A |
| Đội hỗ trợ | TK-003 | Chính sách A | 0 | 0 | 1 | 03/01/2024 | Công ty A |

Phép tính kiểm tra:
Số lượng dòng SLA có trạng thái thất bại (0 + 0 + 1) = 1.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Trung tâm Hỗ trợ → Báo cáo → xb_helpdesk.menu_helpdesk_sla_report | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Thất bại SLA lấy từ đâu?
Đếm số lượng dòng SLA có trạng thái là failed. Nguồn: Số lượng thất bại SLA. Xem mục 7.

#### Cột Ngày tạo lấy từ đâu?
Lấy từ trường Ngày tạo (create_date) của phiếu hỗ trợ. Nguồn: Ngày tạo. Xem mục 7.

#### Cột Công ty lấy từ đâu?
Lấy từ trường Công ty (company_id) của phiếu hỗ trợ. Nguồn: Công ty. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng và số dư?
Báo cáo không có dòng tổng riêng và không có số dư đầu kỳ hoặc cuối kỳ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
