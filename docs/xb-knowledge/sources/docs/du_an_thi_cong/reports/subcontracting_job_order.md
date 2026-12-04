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
Báo cáo Đơn đặt hàng gia công (Subcontracting Job Order) được sử dụng để quản lý và theo dõi tiến độ thực hiện các công việc thuê ngoài của dự án. Nhân viên quản lý dự án và bộ phận sản xuất sử dụng báo cáo này để kiểm soát các hạng mục bàn giao, thời hạn hoàn thành và trạng thái thực hiện của từng đơn hàng. Dữ liệu báo cáo được trích xuất từ các chứng từ Đơn đặt hàng gia công, bao gồm thông tin dự án, mã đơn hàng, đối tác khách hàng và chi tiết các hạng mục bàn giao.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Báo cáo được in từ chứng từ Công việc (Project Task).
*   Hệ thống lặp qua danh sách các sản phẩm bàn giao của từng công việc để sinh dòng cho bảng chi tiết sản phẩm bàn giao.
*   Mẫu in hiển thị các thông tin cơ bản của công việc bao gồm: Dự án, Hạn chót, Số công việc, Khách hàng, Mô tả, Nhà thầu phụ và thông tin chi tiết của từng sản phẩm bàn giao như Tên, Mô tả, Ngày bắt đầu, Ngày kết thúc, Trạng thái, Chi phí công việc, Giờ làm việc, Số lượng kế hoạch, Đơn vị tính và Số lượng hoàn thành.
*   Các dòng trong bảng sản phẩm bàn giao được lọc dựa trên danh sách sản phẩm bàn giao liên kết với công việc.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm 2 nhóm tiêu đề gộp:
- Nhóm 1: Dự án, Hạn chót
- Nhóm 2: Số công việc, Khách hàng

Các hàng tiêu đề này hiển thị thông tin chung cho các chứng từ được chọn.

#### Phần thân
Báo cáo hiển thị thông tin chi tiết của các chứng từ và các hạng mục bàn giao liên quan. Cấu trúc hiển thị gồm:
- Thông tin chung của chứng từ: Nhà thầu phụ, Đơn đặt hàng công việc thầu phụ, Có/Không.
- Chi tiết hạng mục bàn giao: Sản phẩm bàn giao, Chi tiết, Ngày bắt đầu, Ngày kết thúc, Trạng thái.

Số lượng cột hiển thị trong phần thân là 5 cột cho mỗi hạng mục bàn giao.

Dữ liệu được sắp xếp theo thứ tự của các chứng từ được chọn.

#### Phần cuối
Chưa xác định [?]

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Deliverable | Deliverable | `t-field=li.name` | Cho biết sản phẩm bàn giao. | Lấy từ trường tên sản phẩm bàn giao (custom_task_deliverable_ids.name). | Tên sản phẩm bàn giao (custom_task_deliverable_ids.name) | [Code] |
| Detail | Detail | `t-field=li.description` | Cho biết chi tiết sản phẩm bàn giao. | Lấy từ trường mô tả (custom_task_deliverable_ids.description). | Mô tả sản phẩm bàn giao (custom_task_deliverable_ids.description) | [Code] |
| Start Date | Start Date | `t-field=li.start_date` | Cho biết ngày bắt đầu. | Lấy từ trường ngày bắt đầu (custom_task_deliverable_ids.start_date). | Ngày bắt đầu sản phẩm bàn giao (custom_task_deliverable_ids.start_date) | [Code] |
| End Date | End Date | `t-field=li.end_date` | Cho biết ngày kết thúc. | [?] | Ngày kết thúc sản phẩm bàn giao (custom_task_deliverable_ids.end_date) | [Code] |
| Status | Status | `t-field=li.status` | Trạng thái của sản phẩm bàn giao. | Lấy từ trường trạng thái của sản phẩm bàn giao. | Trạng thái (li.status) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Deliverable | Detail | Start Date | End Date | Status |
|---|---|---|---|---|
| Sản phẩm A | Mô tả A | 01/01/2024 | 10/01/2024 | Hoàn thành |
| Sản phẩm B | Mô tả B | 02/01/2024 | 15/01/2024 | Đang thực hiện |
| Sản phẩm C | Mô tả C | 03/01/2024 | 20/01/2024 | Chưa bắt đầu |

Số liệu minh họa:
Sản phẩm A (Mô tả A) + Sản phẩm B (Mô tả B) = Sản phẩm C (Mô tả C)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Deliverable lấy từ đâu?
Lấy từ trường tên sản phẩm bàn giao (custom_task_deliverable_ids.name). Nguồn: Tên sản phẩm bàn giao. Xem mục 7.

#### Cột Detail lấy từ đâu?
Lấy từ trường mô tả (custom_task_deliverable_ids.description). Nguồn: Mô tả sản phẩm bàn giao. Xem mục 7.

#### Cột Start Date lấy từ đâu?
Lấy từ trường ngày bắt đầu (custom_task_deliverable_ids.start_date). Nguồn: Ngày bắt đầu sản phẩm bàn giao. Xem mục 7.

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
