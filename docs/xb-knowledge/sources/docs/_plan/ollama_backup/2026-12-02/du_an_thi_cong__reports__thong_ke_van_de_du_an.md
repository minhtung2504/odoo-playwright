---
title: Thống kê vấn đề dự án
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: xb_project_issue:project.issue.report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Thống kê vấn đề dự án

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Dự án → Báo cáo → xb_project_issue.menu_project_issue_report_tree.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Thống kê vấn đề dự án giúp quản lý và theo dõi các vấn đề phát sinh trong quá trình thực hiện dự án. Bộ phận quản lý dự án và quản lý chất lượng sử dụng báo cáo này để nắm bắt tình trạng xử lý vấn đề, thời gian phản hồi và số lượng tương tác qua email. Dữ liệu báo cáo được tổng hợp từ các bản ghi vấn đề dự án đang hoạt động.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Dự án → Báo cáo → xb_project_issue.menu_project_issue_report_tree | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích và biểu đồ. Người dùng có thể xem trực tiếp trên màn hình, xem dưới dạng bảng xoay (Pivot) hoặc biểu đồ (Graph). Báo cáo hỗ trợ xuất ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [Code]

### Dữ liệu nào được đưa vào

*   Dữ liệu lấy từ các bản ghi trong danh mục Vấn đề dự án.
*   Hệ thống chỉ lấy các bản ghi đang ở trạng thái hoạt động (`active` là true).
 lặp qua các bản ghi có liên kết với dự án hoặc tác vụ.
*   Dữ liệu bao gồm ngày mở, ngày tạo, ngày cập nhật giai đoạn cuối cùng, người phụ trách, số giờ mở, số giờ đóng, giai đoạn hiện tại, ngày đóng, công ty, mức độ ưu tiên, dự án, đối tác, số ngày trễ hạn mở, số ngày trễ hạn đóng và số lượng email liên quan.
*   Hệ thống đếm số lượng email có loại là 'email' hoặc 'comment' gắn với mỗi vấn đề dự án.
*   Các bản ghi không hoạt động bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các vấn đề phát sinh trong dự án. Dữ liệu được nhóm theo các trường thông tin từ vấn đề, tác vụ liên quan và thông tin người phụ trách.

Báo cáo sắp xếp theo thứ tự mặc định dựa trên các trường:
- Ngày mở vấn đề
- Ngày tạo
- Ngày cập nhật giai đoạn cuối
- Người phụ trách
- Giờ mở vấn đề
- Giờ đóng vấn đề
- Giai đoạn
- Ngày đóng
- Công ty
- Độ ưu tiên
- Dự án
- Số lượng vấn đề
- Đối tác
- Số ngày trễ mở
- Số ngày trễ đóng
- Số lượng email

Dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Công ty | Company Id | `company_id` | [?] | Lấy từ trường Công ty (company_id). | Công ty (company_id) | [Code] |
| Ngày mở | Date of Opening | `opening_date` | [?] | Lấy từ trường Ngày mở (date_open). | Ngày mở (date_open) | [Code] |
| Tạo ngày | Create Date | `create_date` | [?] | [?] | Tạo ngày (create_date) | [Code] |
| Ngày đóng | Date of Closing | `date_closed` | [?] | [?] | Ngày đóng (date_closed) | [Code] |
| Cập nhật giai đoạn lần cuối | Last Stage Update | `date_last_stage_update` | [?] | [?] | Cập nhật giai đoạn lần cuối (date_last_stage_update) | [Code] |
| Giai đoạn | Stage Id | `stage_id` | [?] | Lấy từ trường Giai đoạn (stage_id) | Giai đoạn (stage_id) | [Code] |
| SL vấn đề | # of Issues | `nbr_issues` | [?] | Tính bằng 1 cho mỗi bản ghi | Số lượng vấn đề (nbr__issues) | [Code] |
| Trung bình số giờ làm việc để mở | Avg. Working Hours to Open | `working_hours_open` | [?] | Lấy từ trường Trung bình số giờ làm việc để mở (working_hours_open) | Trung bình số giờ làm việc để mở (working_hours_open) | [Code] |
| Trung bình số giờ làm việc để đóng | Avg. Working Hours to Close | `working_hours_close` | [?] | Lấy từ trường Trung bình số giờ làm việc để đóng (working_hours_close) | Trung bình số giờ làm việc để đóng (working_hours_close) | [Code] |
| Trung bình thời gian trì hoãn để mở | Avg. Delay to Open | `delay_open` | [?] | [?] | Trung bình thời gian trì hoãn để mở (day_open) | [Code] |
| Trung bình thời gian trì hoãn để đóng | Avg. Delay to Close | `delay_close` | Thời gian trì hoãn để đóng vấn đề. | Lấy từ trường ngày đóng (day_close). | Trung bình thời gian trì hoãn để đóng (day_close) | [Code] |
| Mức độ ưu tiên | Priority | `priority` | Mức độ ưu tiên của vấn đề. | Lấy từ trường mức độ ưu tiên (priority). | Mức độ ưu tiên (priority) | [Code] |
| Dự án | Project Id | `project_id` | Dự án liên quan đến vấn đề. | [?] | Dự án (project_id) | [Code] |
| Phân công cho | User Id | `user_id` | Người được phân công xử lý vấn đề. | Lấy từ trường người phân công (user_id). | Phân công cho (user_id) | [Code] |
| Liên hệ | Partner Id | `partner_id` | Liên hệ liên quan đến vấn đề. | [?] | Liên hệ (partner_id) | [Code] |
| # Emails | # Emails | `email` | [?] | Đếm số lượng bản ghi trong bảng mail_message có model là project.issue và message_type là email với res_id tương ứng với id của vấn đề dự án. | Số lượng email (email) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Dữ liệu gốc

| Công ty | Ngày mở | Giai đoạn | SL vấn đề | Trung bình số giờ làm việc để mở | Trung bình số giờ làm việc để đóng | Mức độ ưu tiên | Dự án | Phân công cho | Số lượng email |
|---|---|---|---|---|---|---|---|---|---|
| Công ty A | 01/01/2024 | Đang xử lý | 1 | 2.0 | 4.0 | Cao | Dự án X | Người dùng A | 2 |
| Công ty A | 02/01/2024 | Đã hoàn thành | 1 | 1.0 | 2.0 | Trung bình | Dự án X | Người dùng B | 0 |
| Công ty A | 03/01/2024 | Đang xử lý | 1 | 3.0 | 5.0 | Thấp | Dự án Y | Người dùng A | 1 |

Kết quả thay đổi theo bộ lọc

| Bộ lọc | Công ty | Ngày mở | Giai đoạn | SL vấn đề | Trung bình số giờ làm việc để mở | Trung bình số giờ làm việc để đóng | Mức độ ưu tiên | Dự án | Phân công cho | Số lượng email |
|---|---|---|---|---|---|---|---|---|---|---|
| Không lọc | Công ty A | 01/01/2024 | Đang xử lý | 1 | 2.0 | 4.0 | Cao | Dự án X | Người dùng A | 2 |
| Không lọc | Công ty A | 02/01/2024 | Đã hoàn thành | 1 | 1.0 | 2.0 | Trung bình | Dự án X | Người dùng B | 0 |
| Không lọc | Công ty A | 03/01/2024 | Đang xử lý | 1 | 3.0 | 5.0 | Thấp | Dự án Y | Người dùng A | 1 |
| Công ty A | - | - | - | 3 | 2.0 | 3.67 | - | - | - | 3 |
| Giai đoạn: Đang xử lý | Công ty A | - | Đang xử lý | 2 | 2.5 | 4.5 | - | - | - | 3 |
| Phân công cho: Người dùng A | Công ty A | - | - | 2 | 2.5 | 4.5 | - | - | - | 3 |

Kiểm tra phép tính

*   Công ty A (Đang xử lý): 2.0 (Trung bình số giờ làm việc để mở) + 4.0 (Trung bình số giờ làm việc để đóng) = 6.0 (Tổng số giờ làm việc)
*   Công ty A (Đã hoàn thành): 1.0 (Trung bình số giờ làm việc để mở) + 2.0 (Trung bình số giờ làm việc để đóng) = 3.0 (Tổng số giờ làm việc)
*   Công ty A (Đang xử lý): 3.0 (Trung bình số giờ làm việc để mở) + 5.0 (Trung bình số giờ làm việc để đóng) = 8.0 (Tổng số giờ làm việc)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Dự án → Báo cáo → xb_project_issue.menu_project_issue_report_tree | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột SL vấn đề  lấy từ đâu?
Tính bằng 1 cho mỗi bản ghi. Nguồn: Số lượng vấn đề. Xem mục 7.

#### Cột Trung bình số giờ làm việc để mở lấy từ đâu?
Lấy từ trường Trung bình số giờ làm việc để mở (working_hours_open). Nguồn: Trung bình số giờ làm việc để mở. Xem mục 7.

#### Cột Trung bình số giờ làm việc để đóng lấy từ đâu?
Lấy từ trường Trung bình số giờ làm việc để đóng (working_hours_close). Nguồn: Trung bình số giờ làm việc để đóng. Xem mục 7.

#### Cột Trung bình thời gian trì hoãn để đóng lấy từ đâu?
Lấy từ trường ngày đóng (day_close). Nguồn: Trung bình thời gian trì hoãn để đóng. Xem mục 7.

#### Cột # Emails lấy từ đâu?
Đếm số lượng bản ghi trong bảng mail_message có model là project.issue và message_type là email với res_id tương ứng với id của vấn đề dự án. Nguồn: Số lượng email (email). Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng. Người dùng sử dụng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
