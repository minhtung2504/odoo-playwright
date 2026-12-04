---
title: Work Package
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: job_costing_work_package:report_work_package
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Work Package

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo gói công việc được sử dụng để quản lý và theo dõi tiến độ thực hiện các hạng mục công việc trong dự án. Quản lý dự án và nhân viên phụ trách sử dụng báo cáo này để kiểm soát số giờ kế hoạch, số giờ còn lại và phân bổ nhân sự cho từng công việc. Dữ liệu báo cáo được lấy từ các chứng từ gói công việc và các công việc liên quan.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo Work Package được trích xuất từ dữ liệu gói công việc.
- Hệ thống lấy dữ liệu từ các gói công việc được chọn.
- Với mỗi gói công việc, hệ thống lặp qua danh sách các công việc con liên quan.
- Các dòng dữ liệu của công việc con được hiển thị dựa trên danh sách công việc con thuộc gói công việc đó.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm các hàng tiêu đề gồm:
- Tên
- Người chịu trách nhiệm
- Dự án
- Ngày
- Khách hàng
- Công ty

Phần thân của báo cáo hiển thị thông tin cho từng gói công việc được chọn. Mỗi gói công việc sẽ hiển thị danh sách các công việc con kèm theo các cột:
- Số công việc
- Tên công việc
- Giờ kế hoạch
- Giờ còn lại
- Giao cho
- Ngày bắt đầu
- Ngày kết thúc

Thứ tự hiển thị các gói công việc dựa trên thứ tự chứng từ được chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Name | - | `o.name` | Tên của gói công việc. | Lấy từ trường Name (o.name). | Tên của gói công việc (o.name) | [Code] |
| Responsible User | - | `o.user_id` | Người chịu trách nhiệm. | Lấy từ trường Responsible User (o.user_id). | Người chịu trách nhiệm (o.user_id) | [Code] |
| Project | - | `o.project_id` | Dự án. | Lấy từ trường Project (o.project_id). | Dự án (o.project_id) | [Code] |
| Date | - | `o.date` | Ngày. | Lấy từ trường Date (o.date). | Ngày (o.date) | [Code] |
| Customer | - | `o.partner_id` | Khách hàng của gói công việc. | Lấy từ trường Partner (partner_id). | Khách hàng (partner_id) | [Code] |
| Company | - | `o.company_id` | Công ty quản lý gói công việc. | Lấy từ trường Company (company_id). | Công ty (company_id) | [Code] |
| (trường) | - | `task.job_number` | Số thứ tự của công việc trong gói công việc | Lấy từ trường Số công việc trong model Gói công việc | Số công việc (nhan) | [Code] |
| (trường) | - | `task.name` | Tên của gói công việc | Lấy từ trường Tên của gói công việc (task.name) | Tên của gói công việc (nhan) | [Code] |
| (trường) | - | `task.allocated_hours` | Số giờ được phân bổ cho công việc. | Lấy từ trường task.allocated_hours. | Số giờ được phân bổ (task.allocated__hours) | [Code] |
| (trường) | - | `task.remaining_hours` | Số giờ còn lại của công việc. | Lấy từ trường task.remaining_hours. | Số giờ còn lại (task.remaining_hours) | [Code] |
| (trường) | - | `task_custom.name` | Tên của thông tin tùy chỉnh. | Lấy từ trường task_custom.name. | Tên thông tin tùy chỉnh (task_custom.name) | [Code] |
| (trường) | - | `task.date_assign` | Ngày giao việc. | Lấy từ trường task.date_assign. | Ngày giao việc (task.date_assign) | [Code] |
| (trường) | - | `task.date_end` | Cho biết ngày kết thúc của công việc. | Lấy từ trường ngày kết thúc của công việc. | Ngày kết thúc của công việc (task.date_end) | [Code] |
| (trường) | - | `o.number` | Cho biết số của gói công việc. | Lấy từ trường số của gói công việc. | Số của gói công việc (o.number) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Work Package hiển thị danh sách các gói công việc kèm theo thông tin chi tiết về người chịu trách nhiệm, dự án, khách hàng và tiến độ thực hiện công việc.

#### Các bộ lọc
Báo cáo hỗ trợ các bộ lọc sau:
- Thời gian: Lọc theo khoảng thời gian của ngày lập gói công việc.
- Dự án: Lọc theo dự án quản lý gói công việc.
- Khách hàng: Lọc theo khách hàng của gói công việc.
- Công ty: Lọc theo công ty quản lý gói công việc.

Các bộ lọc này ảnh hưởng đến các dòng phát sinh và dòng tổng trong báo cáo.

#### Cột báo cáo


#### Ví dụ số liệu minh họa
Bảng sau mô tả dữ liệu gốc và kết quả khi thay đổi bộ lọc.

Dữ liệu gốc:
| Name | Responsible User | Project | Date | Customer | Company | (trường) | (trường) | (trường) | (trường) | (trường) | (trường) | (trường) | (trường) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gói A | User 1 | Dự án 1 | 01/01/2024 | Khách 1 | Công ty 1 | 1 | Gói A | 10 | 5 | Tùy chỉnh 1 | 01/01/2024 | 02/01/2024 | WP001 |
| Gói B | User 2 | Dự án 2 | 02/01/2024 | Khách 2 | Công ty 1 | 2 | Gói B | 20 | 10 | Tùy chỉnh 2 | 02/01/2024 | 03/01/2024 | WP002 |

Kết quả thay đổi bộ lọc:
| Bộ lọc | Name | Responsible User | Project | Date | Customer | Company | (trường) | (trường) | (trường) | (trường) | (trường) | (trường) | (trường) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Không lọc | Gói A | User 1 | Dự án 1 | 01/01/2024 | Khách 1 | Công ty 1 | 1 | Gói A | 10 | 5 | Tùy chỉnh 1 | 01/01/2024 | 02/01/2024 | WP001 |
| Không lọc | Gói B | User 2 | Dự án 2 | 02/01/2024 | Khách 2 | Công ty 1 | 2 | Gói B | 20 | 10 | Tùy chỉnh 2 | 02/01/2024 | 03/01/2024 | WP002 |
| Dự án 1 | Gói A | Dự án 1 | 01/01/2024 | Khách 1 | Công ty 1 | 1 | Gói A | 10 | 5 | Tùy chỉnh 1 | 01/01/2024 | 02/01/2024 | WP001 |
| Khách 2 | Gói B | Dự án 2 | 02/01/2024 | Khách 2 | Công ty 1 | 2 | Gói B | 20 | 10 | Tùy chỉnh 2 | 02/01/2024 | 03/01/2024 | WP002 |

Kiểm tra phép tính: 10 (Số giờ được phân bổ) - 5 (Số giờ còn lại) = 5 (Số giờ đã hoàn thành).

#### So sánh các hình thức xuất báo cáo
- Xem trực tiếp trên màn hình: Hiển thị đầy đủ các cột trong bảng báo cáo với định dạng văn bản thông thường.
- In PDF: Giữ nguyên các cột và định dạng số của báo cáo trên màn hình.
- Xuất Excel: Các cột được giữ nguyên, định dạng số âm và ngày tháng tuân theo cấu hình của hệ thống.

> **Lưu ý:** Các giá trị số trong báo cáo được hiển thị dựa trên cấu hình của hệ thống.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Name lấy từ đâu?
Lấy từ trường Name (o.name). Nguồn: Tên của gói công việc. Xem mục 7.

#### Cột Responsible User lấy từ đâu?
Lấy từ trường Responsible User (o.user_id). Nguồn: Người chịu trách nhiệm. Xem mục 7.

#### Cột Project lấy từ đâu?
Lấy từ trường Project (o.project_id). Nguồn: Dự án. Xem mục 7.

#### Cột Date lấy từ đâu?
Lấy từ trường Date (o.date). Nguồn: Ngày. Xem mục 7.

#### Cột Customer lấy từ đâu?
Lấy từ trường Partner (partner_id). Nguồn: Khách hàng. Xem mục 7.

#### Vì sao báo cáo không hiển thị dòng tổng?
Báo cáo không có dòng tổng riêng. Nội dung hiển thị dựa trên chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
