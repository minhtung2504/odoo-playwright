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
Báo cáo Dự án được sử dụng để quản lý và theo dõi tiến độ thực hiện các công việc trong dự án. Quản lý dự án và các bên liên quan sử dụng báo cáo này để nắm bắt tình trạng thực hiện công việc từ các dữ liệu của các công việc thuộc dự án.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
- In từ chứng từ Dự án.
- Vòng lặp qua các công việc trong mỗi dự án để sinh dòng.
- Các dòng con được lọc theo danh sách công việc của dự án.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Project Report hiển thị thông tin chi tiết về các công việc trong dự án.

#### Phần đầu
Báo cáo bao gồm các hàng tiêu đề sau:
- Khách hàng và Quản lý dự án.
- Loại hình thi công và Địa điểm.
- Các cột tiêu đề: Tên công việc, Giờ kế hoạch, Giờ thực tế, Giờ còn lại, Người được chỉ định, Ngày chỉ định, Hạn chót, Giai đoạn.

#### Phần thân
Báo cáo hiển thị danh sách các công việc dựa trên danh sách công việc của dự án. Các dòng được sắp xếp theo thứ tự chứng từ được chọn.

Mỗi dòng hiển thị các thông tin:
- Tên công việc.
- Giờ kế hoạch.
- Giờ thực tế.
- Giờ còn lại.
- Người được chỉ định.
- Ngày chỉ định.
- Hạn chót.
- Giai đoạn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Task Name | Task Name | `t-field=task.name` | Tên của công việc. | Lấy từ trường task.name. | Tên công việc (task.name) | [Code] |
| Planned Hours | Planned Hours | `t-field=task.allocated_hours` | Số giờ dự kiến. | Lấy từ trường task.allocated_hours. | Số giờ dự kiến (task.allocated_hours) | [Code] |
| Spent Hours | Spent Hours | `t-field=task.effective_hours` | Số giờ đã thực hiện. | Lấy từ trường task.effective_hours. | Số giờ đã thực hiện (task.effective_hours) | [Code] |
| Remaining Hours | Remaining Hours | `t-field=task.remaining_hours` | Số giờ còn lại. | Lấy từ trường task.remaining_hours. | Số giờ còn lại (task.remaining_hours) | [Code] |
| Assigned To | Assigned To | `t-field=task.user_ids` | Người được giao nhiệm vụ. | Lấy từ trường user_ids của công việc. | Người được giao nhiệm vụ (task.user_ids) | [Code] |
| Assigning Date | Assigning Date | `t-field=task.date_assign` | Ngày giao nhiệm vụ. | Lấy từ trường date_assign của công việc. | Ngày giao nhiệm vụ (task.date_assign) | [Code] |
| Deadline | Deadline | `t-field=task.date_deadline` | Hạn chót của công việc. | Lấy từ trường date_deadline của công việc. | Hạn chót của công việc (task.date_deadline) | [Code] |
| Stage | Stage | `t-field=task.stage_id.name` | Giai đoạn của công việc. | Lấy từ trường name của stage_id. | Giai đoạn của công việc (task.stage_id.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Mức tin cậy: [Code]

### Báo cáo dự án

Báo cáo dự án cung cấp thông tin chi tiết về tiến độ và nguồn lực của các công việc trong dự án.

#### Các bộ lọc
Báo cáo hỗ trợ các bộ lọc sau:
- Giai đoạn: Lọc dữ liệu theo giai đoạn của công việc.
- Người được giao nhiệm vụ: Lọc dữ liệu theo người chịu trách nhiệm thực hiện.
- Hạn chót: Lọc dữ liệu theo thời gian hoàn thành dự kiến.
- Tên công việc: Lọc dữ liệu theo tên cụ thể của công việc.

Các bộ lọc này ảnh hưởng đến các phần sau:
- Đầu kỳ: Không thay đổi.
- Dòng phát sinh: Lọc các dòng công việc khớp với điều kiện chọn.
- Dòng tổng: Tính tổng dựa trên các dòng phát sinh sau khi lọc.
- Cuối kỳ: Không thay đổi.
- Cột hiển thị: Hiển thị các cột quy định cho các công việc thỏa mãn điều kiện lọc.

#### Bảng cột


#### Ví dụ
Bảng sau là ví dụ số liệu minh họa cho báo cáo dự án.

| Task Name | Planned Hours | Spent Hours | Remaining Hours | Assigned To | Assigning Date | Deadline | Stage |
|---|---|---|---|---|---|---|---|
| Thiết kế UI | 10 | 5 | 5 | Nguyễn Văn A | 2023-10-01 | 2023-10-10 | Đang thực hiện |
| Lập trình API | 20 | 10 | 10 | Trần Thị B | 2023-10-02 | 2023-10-15 | Chưa bắt đầu |
| Kiểm thử | 5 | 0 | 5 | Nguyễn Văn A | 2023-10-05 | 2023-10-20 | Chưa bắt đầu |

Kiểm tra phép tính:
Planned Hours (10) - Spent Hours (5) = Remaining Hours (5)

Đổi bộ lọc:
Khi chọn bộ lọc Giai đoạn là "Đang thực hiện", báo cáo chỉ hiển thị dòng "Thiết kế UI".
- Đầu kỳ: 0
- Dòng phát sinh: Thiết kế UI (Planned: 10, Spent: 5, Remaining: 5)
- Dòng tổng: Planned: 10, Spent: 5, Remaining: 5
- Cuối kỳ: 0
- Cột hiển thị: Task Name, Planned Hours, Spent Hours, Remaining Hours, Assigned To, Assigning Date, Deadline, Stage.

#### So sánh cách xuất
- Xem trực tiếp trên màn hình: Hiển thị dữ liệu dạng bảng với các cột quy định.
- In PDF: Hiển thị dữ liệu tương tự màn hình, định dạng theo mẫu báo cáo chuẩn.
- Xuất Excel: Hiển thị dữ liệu tương tự màn hình, định dạng theo các cột quy định.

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
Lấy từ trường task.effective_hours. Nguồn: Số giờ đã thực hiện. Xem mục 7.

#### Cột Remaining Hours lấy từ đâu?
Lấy từ trường task.remaining_hours. Nguồn: Số giờ còn lại. Xem mục 7.

#### Cột Assigned To lấy từ đâu?
Lấy từ trường user_ids của công việc. Nguồn: Người được giao nhiệm vụ. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
