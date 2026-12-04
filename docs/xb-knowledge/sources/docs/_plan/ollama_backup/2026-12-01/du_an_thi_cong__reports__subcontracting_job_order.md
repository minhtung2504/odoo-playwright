---
title: Subcontracting Job Order
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: job_order_subcontracting_extend:report_action_subcontractor_joborder
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Subcontracting Job Order

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Đơn đặt hàng gia công (Subcontracting Job Order) được sử dụng để quản lý và theo dõi tiến độ thực hiện các hạng mục công việc thuê ngoài trong dự án. Bộ phận quản lý dự án và đơn vị sản xuất sử dụng báo cáo này để kiểm soát các sản phẩm bàn giao, thời hạn hoàn thành và khối lượng công việc thực tế. Dữ liệu báo cáo được trích xuất từ các chứng từ Đơn đặt hàng gia công.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Báo cáo được in từ chứng từ Công việc.
*   Hệ thống lặp qua danh sách các chứng từ được chọn và cho mỗi chứng từ, lặp qua các dòng thuộc Sản phẩm bàn giao.
*   Các dòng con thuộc Sản phẩm bàn giao được hiển thị dựa trên danh sách liên kết với chứng từ.
*   Các trường thông tin hiển thị bao gồm: Tên dự án, Hạn chót, Số công việc, Khách hàng, Nhà thầu phụ, Mô tả, và các thông tin chi tiết của Sản phẩm bàn giao như Tên, Mô tả, Ngày bắt đầu, Ngày kết thúc, Trạng thái, Số giờ làm việc, Số lượng kế hoạch, Đơn vị tính và Số lượng hoàn thành.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các hàng tiêu đề sau:
- Dự án, Hạn chót
- Số công việc, Khách hàng
- Nhà thầu phụ, Đơn hàng gia công (Có/Không)
- Sản phẩm bàn giao, Chi tiết, Ngày bắt đầu, Ngày kết thúc, Trạng thái

#### Phần thân
Báo cáo hiển thị danh sách các sản phẩm bàn giao thuộc đơn hàng gia công. Mỗi dòng hiển thị các thông tin sau:
- Tên sản phẩm bàn giao
- Mô tả
- Ngày bắt đầu
- Ngày kết thúc
- Trạng thái
- Đơn giá gia công
- Số giờ thực hiện
- Số lượng kế hoạch
- Đơn vị tính
- Số lượng hoàn thành

Các dòng được sắp xếp theo thứ tự chứng từ được chọn.

#### Phần cuối
Chưa xác định [?]

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Deliverable | Deliverable | `t-field=li.name` | Cho biết sản phẩm bàn giao. | Lấy từ trường Name của sản phẩm bàn giao. | Tên sản phẩm bàn giao (custom_task__deliverable_ids.name) | [Code] |
| Detail | Detail | `t-field=li.description` | Cho biết chi tiết nội dung. | Lấy từ trường Description của sản phẩm bàn giao. | Chi tiết nội dung (custom_task_deliverable_ids.description) | [Code] |
| Start Date | Start Date | `t-field=li.start_date` | Cho biết ngày bắt đầu. | Lấy từ trường Start Date của sản phẩm bàn giao. | Ngày bắt đầu (custom_task_deliverable_ids.start_date) | [Code] |
| End Date | End Date | `t-field=li.end_date` | Cho biết ngày kết thúc. | Lấy từ trường End Date của sản phẩm bàn giao. | Ngày kết thúc (custom_task_deliverable_ids.end_date) | [Code] |
| Status | Status | `t-field=li.status` | Trạng thái của sản phẩm bàn giao. | Lấy từ trường trạng thái của sản phẩm bàn giao. | Trạng thái (li.status) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Deliverable | Detail | Start Date | End Date | Status |
|---|---|---|---|---|
| Sản phẩm A | Nội dung A | 01/01/2024 | 10/01/2024 | Hoàn thành |
| Sản phẩm B | Nội dung B | 02/01/2024 | 15/01/2024 | Đang thực hiện |
| Sản phẩm C | Nội dung C | 03/01/2024 | 20/01/2024 | Chưa bắt đầu |

Phép tính kiểm tra:
Sản phẩm A (Nội dung A) + Sản phẩm B (Nội dung B) = Sản phẩm C (Nội dung C) [?]

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Deliverable lấy từ đâu?
Lấy từ trường Name của sản phẩm bàn giao. Nguồn: Tên sản phẩm bàn giao. Xem mục 7.

#### Cột Detail lấy từ đâu?
Lấy từ trường Description của sản phẩm bàn giao. Nguồn: Chi tiết nội dung. Xem mục 7.

#### Cột Start Date lấy từ đâu?
Lấy từ trường Start Date của sản phẩm bàn giao. Nguồn: Ngày bắt đầu. Xem mục 7.

#### Cột End Date lấy từ đâu?
Lấy từ trường End Date của sản phẩm bàn giao. Nguồn: Ngày kết thúc. Xem mục 7.

#### Cột Status lấy từ đâu?
Lấy từ trường trạng thái của sản phẩm bàn giao. Nguồn: Trạng thái. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
