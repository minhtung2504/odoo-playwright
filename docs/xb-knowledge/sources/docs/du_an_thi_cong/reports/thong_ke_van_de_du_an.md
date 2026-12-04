---
title: Thống kê vấn đề dự án
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: xb_project_issue:project.issue.report
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Thống kê vấn đề dự án

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Dự án → Báo cáo → xb_project_issue.menu_project_issue_report_tree.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Thống kê vấn đề dự án giúp quản lý dự án theo dõi và phân tích các vấn đề phát sinh trong quá trình thực hiện. Người quản lý dự án và các bên liên quan sử dụng báo cáo này để nắm bắt tiến độ xử lý, thời gian phản hồi và khối lượng công việc của từng vấn đề. Dữ liệu báo cáo được tổng hợp từ các chứng từ vấn đề dự án đang hoạt động.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Dự án → Báo cáo → xb_project_issue.menu_project_issue_report_tree | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích và bảng xoay (pivot). Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [Code]

### Thống kê vấn đề dự án

Báo cáo này cung cấp cái nhìn tổng quan về các vấn đề phát sinh trong dự án, giúp quản lý theo dõi tiến độ xử lý và khối lượng công việc của đội ngũ.

#### Dữ liệu nào được đưa vào
Báo cáo lấy dữ liệu từ các thông tin sau:
- Dữ liệu được lấy từ các bản ghi trong danh mục Vấn đề dự án.
- Hệ thống chỉ lấy các bản ghi đang ở trạng thái hoạt động (`active` là `true`).
- Các bản ghi không hoạt động sẽ bị loại bỏ khỏi báo cáo.
- Các trường thông tin bao gồm: ngày mở, ngày tạo, ngày cập nhật giai đoạn cuối, người phụ trách, số giờ mở, số giờ đóng, giai đoạn hiện tại, ngày đóng, công ty, mức độ ưu tiên, dự án liên quan, đối tác liên quan, số ngày trễ hạn mở, số ngày trễ hạn đóng và số lượng email liên quan.
- Số lượng email được tính dựa trên các tin nhắn thuộc loại Email hoặc Bình luận có liên quan đến vấn đề dự án.
- Các thông tin khác chưa xác định [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [Code]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo hiển thị danh sách các vấn đề dự án đang hoạt động. Dữ liệu được nhóm theo các trường thông tin từ ngày mở, ngày tạo, đến các thông tin về thời gian xử lý và trạng thái của vấn đề.

Các cột hiển thị bao gồm:
*   Ngày mở
*   Ngày tạo
*   Ngày cập nhật giai đoạn cuối
*   Người thực hiện
*   Thời gian mở
*   Thời gian đóng
*   Giai đoạn
*   Ngày đóng
*   Công ty
*   Độ ưu tiên
*   Dự án
*   Số lượng vấn đề
*   Đối tác
*   Ngày trễ mở
*   Ngày trễ đóng
*   Số lượng email

Báo cáo sắp xếp theo thứ tự mặc định của hệ thống. Các dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Công ty | Company Id | `company_id` | Công ty quản lý vấn đề dự án. | Lấy từ trường công ty (company_id). | Công ty (company_id) | [Code] |
| Ngày mở | Date of Opening | `opening_date` | Ngày mở vấn đề dự án. | Lấy từ trường ngày mở (date_open). | Ngày mở (date_open) | [Code] |
| Tạo ngày | Create Date | `create_date` | Tên ngày tạo vấn đề dự án. | Lấy từ trường ngày tạo (create_date). | Ngày tạo (create_date) | [Code] |
| Ngày đóng | Date of Closing | `date_closed` | [?] | Lấy từ trường ngày đóng (date_closed). | Ngày đóng (date_closed) | [Code] |
| Cập nhật giai đoạn lần cuối | Last Stage Update | `date_last_stage_update` | Thời điểm cập nhật trạng thái giai đoạn của vấn đề. | Lấy từ trường ngày cập nhật giai đoạn cuối cùng (date_last_stage_update). | Ngày cập nhật giai đoạn cuối cùng (date_last_stage_update) | [Code] |
| Giai đoạn | Stage Id | `stage_id` | Giai đoạn hiện tại của vấn đề. | Lấy từ trường ID giai đoạn (stage_id). | Giai đoạn (stage_id) | [Code] |
| SL vấn đề | # of Issues | `nbr_issues` | Số lượng vấn đề. | Giá trị cố định là 1 cho mỗi bản ghi vấn đề. | Số lượng vấn đề (nbr_issues) | [Code] |
| Trung bình số giờ làm việc để mở | Avg. Working Hours to Open | `working_hours_open` | [?] | Lấy từ trường số giờ làm việc để mở (working_hours_open). | Trung bình số giờ làm việc để mở (working_hours_open) | [Code] |
| Trung bình số giờ làm việc để đóng | Avg. Working Hours to Close | `working_hours_close` | Thời gian trung bình để hoàn thành việc đóng vấn đề. | Lấy giá trị từ trường working_hours_close. | Số giờ làm việc để đóng (working__hours_close) | [Code] |
| Trung bình thời gian trì hoãn để mở | Avg. Delay to Open | `delay_open` | Thời gian trung bình trì hoãn khi mở vấn đề. | Lấy giá trị từ trường day_open. | Thời gian trì hoãn để mở (day_open) | [Code] |
| Trung bình thời gian trì hoãn để đóng | Avg. Delay to Close | `delay_close` | Thời gian trung bình trì hoãn khi đóng vấn đề. | [?] | Thời gian trì hoãn để đóng (day_close) | [Code] |
| Mức độ ưu tiên | Priority | `priority` | Mức độ ưu tiên của vấn đề. | Lấy giá trị từ trường priority. | Mức độ ưu tiên (priority) | [Code] |
| Dự án | Project Id | `project_id` | Cho biết dự án liên quan đến vấn đề. | Lấy từ trường Dự án (project_id). | Dự án (project_id) | [Code] |
| Phân công cho | User Id | `user_id` | Cho biết người được phân công xử lý vấn đề. | Lấy từ trường Phân công cho (user_id). | Phân công cho (user_id) | [Code] |
| Liên hệ | Partner Id | `partner_id` | Cho biết đối tác liên quan đến vấn đề. | Lấy từ trường Liên hệ (partner_id). | Liên hệ (partner_id) | [Code] |
| # Emails | # Emails | `email` | Cho biết số lượng email liên quan đến vấn đề. | [?] | Số lượng email (email) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo Thống kê vấn đề dự án hiển thị danh sách các vấn đề phát sinh trong dự án dựa trên dữ liệu từ bảng vấn đề dự án.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ

Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
Báo cáo này cung cấp thông tin chi tiết về các vấn đề phát sinh trong quá trình thực hiện dự án, bao gồm thời gian xử lý, các giai đoạn hiện tại và mức độ ưu tiên của từng vấn đề.

#### Các bộ lọc
Báo cáo hỗ trợ các bộ lọc sau:
- Công ty: Lọc dữ liệu theo công ty quản lý vấn đề.
- Ngày mở: Lọc theo ngày phát sinh vấn đề.
- Giai đoạn: Lọc theo trạng thái giai đoạn hiện tại của vấn đề.
- Mức độ ưu tiên: Lọc theo mức độ quan trọng của vấn đề.

Các bộ lọc này ảnh hưởng đến:
- Đầu kỳ: Không áp dụng.
- Dòng phát sinh: Lọc các bản ghi vấn đề dựa trên điều kiện chọn.
- Dòng tổng: Tổng hợp số lượng vấn đề và thời gian trung bình dựa trên bộ lọc.
- Cuối kỳ: Không áp dụng.
- Cột hiển thị: Hiển thị các cột liên quan đến dự án, người phụ trách và đối tác.

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| Công ty | Ngày mở | Tạo ngày | Ngày đóng | Cập nhật giai đoạn lần cuối | Giai đoạn | SL vấn đề | Trung bình số giờ làm việc để mở | Trung bình số giờ làm việc để đóng | Mức độ ưu tiên | Dự án | Phân công cho | Liên hệ | # Emails |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Công ty A | 01/01/2024 | 01/01/2024 | 02/01/2024 | 02/01/2024 | Hoàn thành | 1 | 2 | 4 | Cao | Dự án 1 | Nhân viên A | Đối tác B | 5 |
| Công ty A | 02/01/2024 | 02/01/2024 | 03/01/2024 | 03/01/2024 | Đang xử lý | 1 | 1 | 3 | Trung bình | Dự án 1 | Nhân viên C | Đối tác C | 2 |
| Công ty B | 03/01/2024 | 03/01/2024 | - | 03/01/2024 | Mới | 1 | 0 | 0 | Thấp | Dự án 2 | Nhân viên B | Đối tác D | 0 |

Phép tính kiểm tra:
1 + 1 = 2 (Số lượng vấn đề tổng cộng)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Dự án → Báo cáo → xb_project_issue.menu_project_issue_report_tree | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột SL vấn đề  lấy từ đâu?
Giá trị cố định là 1 cho mỗi bản ghi vấn đề. Nguồn: Số lượng vấn đề. Xem mục 7.

#### Cột Trung bình số giờ làm việc để mở lấy từ đâu?
Lấy từ trường số giờ làm việc để mở (working_hours_open). Nguồn: Trung bình số giờ làm việc để mở. Xem mục 7.

#### Cột Trung bình số giờ làm việc để đóng lấy từ đâu?
Lấy giá trị từ trường working_hours_close. Nguồn: Số giờ làm việc để đóng. Xem mục 7.

#### Cột Trung bình thời gian trì hoãn để mở lấy từ đâu?
Lấy giá trị từ trường day_open. Nguồn: Thời gian trì hoãn để mở. Xem mục 7.

#### Cột Công ty lấy từ đâu?
Lấy từ trường công ty (company_id). Nguồn: Công ty. Xem mục 7.

#### Vì sao báo cáo Thống kê vấn đề dự án không có dòng tổng và số dư?
Báo cáo này không có dòng tổng riêng, không có số dư đầu kỳ và không có số dư cuối kỳ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
