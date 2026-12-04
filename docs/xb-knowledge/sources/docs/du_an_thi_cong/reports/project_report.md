---
title: Project Report
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: odoo_job_costing_management:project_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Project Report

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Dự án được sử dụng để quản lý và theo dõi tiến độ thực hiện các công việc trong dự án. Quản lý dự án và các bên liên quan sử dụng báo cáo này để kiểm soát khối lượng công việc, thời gian dự kiến và thời gian thực tế đã thực hiện. Dữ liệu báo cáo được tổng hợp từ các công việc thuộc dự án.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
- In từ mẫu của Dự án.
- Vòng lặp qua các công việc trong mỗi dự án để sinh dòng.
- Các dòng con được lọc theo danh sách công việc thuộc dự án.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Project Report hiển thị thông tin chi tiết về các công việc trong dự án.

#### Phần đầu
Báo cáo bao gồm các hàng tiêu đề sau:
- Khách hàng và Quản lý dự án
- Loại hình thi công và Địa điểm
- Tên công việc, Giờ kế hoạch, Giờ thực tế, Giờ còn lại, Người được giao, Ngày giao, Hạn chót và Giai đoạn

#### Phần thân
Dữ liệu được hiển thị theo thứ tự các chứng từ được chọn. Mỗi dự án sẽ hiển thị danh sách các công việc thuộc dự án đó. Các cột hiển thị bao gồm:
- Tên công việc
- Giờ kế hoạch
- Giờ thực tế
- Giờ còn lại
- Người được giao
- Ngày giao
- Hạn chót
- Giai đoạn

#### Phần cuối
Chưa xác định [?]

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Task Name | Task Name | `t-field=task.name` | Tên của công việc. | Lấy từ trường task.name. | Tên công việc (task.name) | [Code] |
| Planned Hours | Planned Hours | `t-field=task.allocated_hours` | Số giờ dự kiến. | Lấy từ trường task.allocated_hours. | Số giờ dự kiến (task.allocated_hours) | [Code] |
| Spent Hours | Spent Hours | `t-field=task.effective_hours` | Số giờ thực tế đã sử dụng. | Lấy từ trường task.effective_hours. | Số giờ thực tế đã sử dụng (task.effective_hours) | [Code] |
| Remaining Hours | Remaining Hours | `t-field=task.remaining_hours` | Số giờ còn lại. | Lấy từ trường task.remaining_hours. | Số giờ còn lại (task.remaining_hours) | [Code] |
| Assigned To | Assigned To | `t-field=task.user_ids` | Người được giao nhiệm vụ. | Lấy từ trường user_ids của tác vụ. | Người được giao nhiệm vụ (task.user_ids) | [Code] |
| Assigning Date | Assigning Date | `t-field=task.date_assign` | Ngày giao nhiệm vụ. | Lấy từ trường date_assign của tác vụ. | Ngày giao nhiệm vụ (task.date_assign) | [Code] |
| Deadline | Deadline | `t-field=task.date_deadline` | Thời hạn hoàn thành. | Lấy từ trường date_deadline của tác vụ. | Thời hạn hoàn thành (task.date_deadline) | [Code] |
| Stage | Stage | `t-field=task.stage_id.name` | Giai đoạn của tác vụ. | Lấy từ trường name của stage_id của tác vụ. | Giai đoạn của tác vụ (task.stage_id.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo dự án hiển thị thông tin chi tiết về các công việc trong dự án, bao gồm thời gian dự kiến, thời gian thực tế và thời gian còn lại của từng tác vụ.

#### Các bộ lọc
Báo cáo hỗ trợ các bộ lọc sau:
- Giai đoạn: Lọc dữ liệu theo giai đoạn của tác vụ.
- Người được giao nhiệm vụ: Lọc dữ liệu theo người chịu trách nhiệm thực hiện.
- Thời hạn hoàn thành: Lọc dữ liệu theo mốc thời gian hoàn thành.
- Tên công việc: Lọc dữ liệu theo tên của tác vụ.

Các bộ lọc này ảnh hưởng đến các phần sau:
- Đầu kỳ: Hiển thị các tác vụ thuộc giai đoạn và người giao nhiệm vụ được chọn trong khoảng thời gian lọc.
- Dòng phát sinh: Hiển thị các tác vụ có sự thay đổi về thời gian hoặc trạng thái trong khoảng thời gian lọc.
- Dòng tổng: Tổng hợp số giờ thực tế và còn lại của các tác vụ thỏa mãn điều kiện lọc.
- Cuối kỳ: Hiển thị trạng thái hiện tại của các tác vụ sau khi áp dụng bộ lọc.
- Cột hiển thị: Các cột hiển thị đều tuân thủ điều kiện lọc của từng tác vụ.

#### So sánh các hình thức xem báo cáo
- Xem trực tiếp trên màn hình: Hiển thị danh sách các tác vụ với đầy đủ thông tin về người giao nhiệm vụ và ngày giao nhiệm vụ.
- In PDF: Hiển thị đầy đủ các cột thông tin, định dạng số âm hiển thị theo quy chuẩn hệ thống.
- Xuất Excel: Hiển thị đầy đủ các cột thông tin, định dạng số âm hiển thị theo quy chuẩn hệên thống.

#### Bảng cột


#### Ví dụ số liệu minh họa
Bảng sau hiển thị dữ liệu mẫu của các tác vụ trong dự án.

| Task Name | Planned Hours | Spent Hours | Remaining Hours | Assigned To | Assigning Date | Deadline | Stage |
|---|---|---|---|---|---|---|---|
| Thiết kế giao diện | 10 | 5 | 5 | Nguyễn Văn A | 2023-10-01 | 2023-10-10 | Đang thực hiện |
| Lập trình API | 20 | 20 | 0 | Trần Thị B | 2023-10-02 | 2023-10-15 | Hoàn thành |
| Kiểm thử hệ thống | 15 | 0 | 15 | Lê Văn C | 2023-10-03 | 2023-10-20 | Chưa bắt đầu |

Kiểm tra phép tính:
Planned Hours (10) - Spent Hours (5) = Remaining Hours (5)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Task Name lấy từ đâu?
Lấy từ trường task.name. Nguồn: Tên công việc. Xem mục 7.

#### Cột Planned Hours lấy từ đâu?
Lấy từ trường task.allocated_hours. Nguồn: Số giờ dự kiến. Xem mục 7.

#### Cột Spent Hours lấy từ đâu?
Lấy từ trường task.effective_hours. Nguồn: Số giờ thực tế đã sử dụng. Xem mục 7.

#### Cột Remaining Hours lấy từ đâu?
Lấy từ trường task.remaining_hours. Nguồn: Số giờ còn lại. Xem mục 7.

#### Cột Assigned To lấy từ đâu?
Lấy từ trường user_ids của tác vụ. Nguồn: Người được giao nhiệm vụ. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Hệ thống in báo cáo theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
