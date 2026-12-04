---
title: Định biên nhân sự
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: job_staffing_plan_manpower:staffing_plan_report_custom
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Định biên nhân sự

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Định biên nhân sự được sử dụng để lập kế hoạch và quản lý nhu cầu nhân sự theo vị trí công việc và cấp bậc trong các giai đoạn khác nhau. Bộ phận Nhân sự và Quản lý sử dụng báo cáo này để theo dõi số lượng nhân sự cần tuyển dụng hoặc điều chuyển. Dữ liệu được trích xuất từ các chứng từ Định biên nhân sự.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo in từ chứng từ kế hoạch định biên nhân sự.
Mỗi chứng từ được chọn sẽ sinh ra các dòng tương ứng với danh sách dòng kế hoạch định biên nhân sự của chứng từ đó.
Mẫu in không có điều kiện ẩn/hiện hoặc lọc dòng nào.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm các hàng tiêu đề và các ô gộp để phân loại thông tin. Báo cáo hiển thị các nhóm tiêu đề sau:
- Nhóm thông tin chung: Tên kế hoạch, Ngày tạo, Từ ngày, Đến ngày, Phòng ban, Người phụ trách, Công ty.
- Nhóm thông tin định biên: Vị trí công việc, Cấp bậc, Năm trước, Năm hiện tại, các cột Quý (1, 2, 3, 4) và các cột Tháng (từ tháng 1 đến tháng 12).
- Nhóm thông tin xác nhận và xử lý: Xác nhận bởi, Ngày xác nhận, Phê duyệt bởi, Ngày phê duyệt, Từ chối bởi, Ngày từ chối, Hoàn thành bởi, Ngày hoàn thành, Hủy bỏ bởi, Ngày hủy bỏ.

Phần thân của báo cáo hiển thị dữ liệu chi tiết cho từng dòng trong kế hoạch định biên nhân sự. Các dòng được hiển thị theo thứ tự của chứng từ được chọn. Mỗi dòng bao gồm các thông tin:
- Tên vị trí công việc, Cấp bậc, Số lượng năm nay, Số lượng năm trước.
- Số lượng cho từng Quý và từng Tháng trong năm.

Phần cuối của báo cáo hiển thị các thông tin bổ sung bao gồm:
- Bình luận.

> **Lưu ý:** Hệ thống không hiển thị dòng tổng trong mẫu báo cáo này.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Job Plan | - | `doc.plan_name` | Cho biết tên kế hoạch. | Lấy từ trường plan_name. | Tên kế hoạch (doc.plan__name) | [Code] |
| Create Date | - | `doc.date_created` | Cho biết ngày tạo. | Lấy từ trường date_created. | Ngày tạo (doc.date_created) | [Code] |
| From Date | - | `doc.from_date` | Cho biết ngày bắt đầu. | Lấy từ trường from_date. | Ngày bắt đầu (doc.from_date) | [Code] |
| To Date | - | `doc.to_date` | Cho biết ngày kết thúc. | Lấy từ trường to_date. | Ngày kết thúc (doc.to_date) | [Code] |
| Department | - | `doc.department_id.name` | Bộ phận của kế hoạch định biên. | Lấy từ trường Department (department_id.name). | Bộ phận (department_id.name) | [Code] |
| Assigned To | - | `doc.assign_user_id.name` | Người được chỉ định cho kế hoạch định biên. | Lấy từ trường Assigned To (assign_user_id.name). | Người được chỉ định (assign_user_id.name) | [Code] |
| Company | - | `doc.company_id.name` | Công ty của kế hoạch định biên. | Lấy từ trường Company (company_id.name). | Công ty (company_id.name) | [Code] |
| Grade | - | `doc.year - 1` | Cấp bậc của kế hoạch định biên. | Tính bằng cách lấy năm (year) trừ đi 1. | Cấp bậc (year - 1) | [Code] |
| (trường) | - | `doc.year` | Cho biết năm của kế hoạch. | Lấy từ trường year (doc.year). | Năm của kế hoạch (doc.year) | [Code] |
| (trường) | - | `line.job_id.name` | Cho biết tên công việc. | Lấy từ trường job_id.name (line.job_id.name). | Tên công việc (line.job_id.name) | [Code] |
| (trường) | - | `line.grade_id.name` | Cho biết cấp bậc. | Lấy từ trường grade_id.name (line.grade_id.name). | Cấp bậc (line.grade__id.name) | [Code] |
| (trường) | - | `line.number_this_year` | Cho biết số lượng nhân sự cho năm nay. | Lấy từ trường number_this_year (line.number_this_year). | Số lượng nhân sự năm nay (line.number_this_year) | [Code] |
| (trường) | - | `line.number_last_year` | Số lượng nhân sự năm trước. | Lấy từ trường số lượng năm trước (line.number_last_year). | Số lượng năm trước (line.number_last_year) | [Code] |
| (trường) | - | `line.quarter1` | Số lượng nhân sự quý 1. | Lấy từ trường số lượng quý 1 (line.quarter1). | Số lượng quý 1 (line.quarter1) | [Code] |
| (trường) | - | `line.quarter2` | Số lượng nhân sự quý 2. | Lấy từ trường số lượng quý 2 (line.quarter2). | Số lượng quý 2 (line.quarter2) | [Code] |
| (trường) | - | `line.quarter3` | Số lượng nhân sự quý 3. | Lấy từ trường số lượng quý 3 (line.quarter3). | Số lượng quý 3 (line.quarter3) | [Code] |
| (trường) | - | `line.quarter4` | Số lượng nhân sự trong Quý 4. | Lấy từ trường line.quarter4. | Số lượng trong Quý 4 (line.quarter4) | [Code] |
| (trường) | - | `line.month1` | Số lượng nhân sử trong tháng 1. | Lấy từ trường line.month1. | Số lượng trong tháng 1 (line.month1) | [Code] |
| (trường) | - | `line.month2` | Số lượng nhân sự trong tháng 2. | Lấy từ trường line.month2. | Số lượng trong tháng 2 (line.month2) | [Code] |
| (trường) | - | `line.month3` | Số lượng nhân sự trong tháng 3. | Lấy từ trường line.month3. | Số lượng trong tháng 3 (line.month3) | [Code] |
| (trường) | - | `line.month4` | Cho biết số lượng nhân sự trong tháng 4. | Lấy từ trường line.month4. | Số lượng trong tháng 4 (line.month4) | [Code] |
| (trường) | - | `line.month5` | Cho biết số lượng nhân sự trong tháng 5. | Lấy từ trường line.month5. | Số lượng trong tháng 5 (line.month5) | [Code] |
| (trường) | - | `line.month6` | Cho biết số lượng nhân sự trong tháng 6. | Lấy từ trường line.month6. | Số lượng trong tháng 6 (line.month6) | [Code] |
| (trường) | - | `line.month7` | [?] | Lấy từ trường line.month7. | Số lượng trong tháng 7 (line.month7) | [Code] |
| (trường) | - | `line.month8` | cho biết số lượng nhân sự tháng 8 | lấy từ trường line.month8 | Số lượng tháng 8 (line.month8) | [Code] |
| (trường) | - | `line.month9` | cho biết số lượng nhân sự tháng 9 | lấy từ trường line.month9 | Số lượng tháng 9 (line.month9) | [Code] |
| (trường) | - | `line.month10` | cho biết số lượng nhân sự tháng 10 | lấy từ trường line.month_10 | Số lượng tháng 10 (line.month10) | [Code] |
| (trường) | - | `line.month11` | [?] | lấy từ trường line.month11 | Số lượng tháng 11 (line.month11) | [Code] |
| (trường) | - | `line.month12` | Số lượng nhân sự trong tháng 12 | Lấy từ trường line.month12 | Số lượng nhân sự trong tháng 12 (line.month12) | [Code] |
| Confirmed by | - | `doc.confirm_user_id.name` | Người xác nhận | Lấy từ trường doc.confirm_user_id.name | Người xác nhận (doc.confirm_user_id.name) | [Code] |
| Confirmed Date | - | `doc.confirm_date` | Ngày xác nhận | Lấy từ trường doc.confirm_date | Ngày xác nhận (doc.confirm_date) | [Code] |
| Approved by | - | `doc.approve_user_id.name` | Người phê duyệt | Lấy từ trường doc.approve_user_id.name | Người phê duyệt (doc.approve_user_id.name) | [Code] |
| Approved Date | - | `doc.approve_date` | [?] | [?] | [?] | [?] |
| Rejected by | - | `doc.reject_user_id.name` | [?] | [?] | [?] | [?] |
| Rejected Date | - | `doc.reject_date` | [?] | [?] | [?] | [?] |
| Done by | - | `doc.done_user_id.name` | [?] | [?] | [?] | [?] |
| Done Date | - | `doc.done_date` | [?] | [?] | [?] | [?] |
| Cancelled By | - | `doc.cancel_user_id.name` | [?] | [?] | [?] | [?] |
| Cancel Date | - | `doc.cancel_date` | [?] | [?] | [?] | [?] |
| (trường) | - | `doc.name_custom` | [?] | [?] | [?] | [?] |
| (trường) | - | `doc.state` | Cho biết trạng thái của bản kế hoạch. | Lấy từ trường trạng thái (doc.state). | Trạng thái (doc.state) | [Code] |
| (trường) | - | `doc.comment` | Cho biết nội dung ghi chú của bản kế hoạch. | Lấy từ trường ghi chú (doc.comment). | Ghi chú (doc.comment) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Job Plan | Create Date | From Date | To Date | Department | Assigned To | Company | Grade | (trường) | (trường) | (trường) | (trường) | (trường) | (trường) | (trường) | (trường) | (trường) | (trường) | (trường) | (trường) | (trường) | (trường) | (trường) | (trường) | (trường) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kế hoạch 2024 | 01/01/2024 | 01/01/2024 | 31/12/2024 | Nhân sự | Nguyễn Văn A | Công ty X | 2023 | 2024 | Lập trình viên | Cấp 1 | 10 | 8 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Kế hoạch 2024 | 01/01/2024 | 01/01/2024 | 31/12/2024 | Nhân sự | Nguyễn Văn A | Công ty X | 2023 | 2024 | Thiết kế | Cấp 2 | 12 | 10 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Kế hoạch 2024 | 01/01/2024 | 01/01/2024 | 31/12/2024 | Nhân sự | Nguyễn Văn A | Công ty X | 2023 | 2024 | Kiểm thử | Cấp 1 | 15 | 12 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |

Kiểm tra phép tính:
10 + 2 = 12
12 + 2 = 14 (chưa xác định [?])
12 + 3 = 15

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Job Plan lấy từ đâu?
Lấy từ trường plan_name. Nguồn: Tên kế hoạch. Xem mục 7.

#### Cột Create Date lấy từ đâu?
Lấy từ trường date_created. Nguồn: Ngày tạo. Xem mục 7.

#### Cột From Date lấy từ đâu?
Lấy từ trường from_date. Nguồn: Ngày bắt đầu. Xem mục 7.

#### Cột To Date lấy từ đâu?
Lấy từ trường to_date. Nguồn: Ngày kết thúc. Xem mục 7.

#### Cột Department lấy từ đâu?
Lấy từ trường Department (department_id.name). Nguồn: Bộ phận. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
