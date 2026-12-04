---
title: Print Maintenance Request
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: asset_mro_maintenance_management:asset_mro_maintenance_equipment_report
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Print Maintenance Request

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để in yêu cầu bảo trì thiết bị. Nhân viên quản lý tài sản và kỹ thuật sử dụng báo cáo này để theo dõi lịch trình bảo trì và kiểm tra danh mục vật tư cần thiết. Dữ liệu được trích xuất từ các chứng từ yêu cầu bảo trì.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   In từ chứng từ yêu cầu bảo trì.
*   Mỗi chứng từ được chọn ra các dòng vật tư và các dòng danh mục kiểm tra.
*   Các dòng vật tư được hiển thị dựa trên danh sách vật tư của chứng từ.
*   Các dòng danh mục kiểm tra được hiển thị dựa trên danh sách danh mục kiểm tra của chứng từ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm các hàng tiêu đề cố định để định danh thông tin chung của yêu cầu bảo trì:
- Người yêu cầu: Hiển thị tên người tạo yêu cầu.
- Nhóm: Hiển thị tên nhóm bảo trì.
- Thiết bị: Hiển thị tên thiết bị.
- Người chịu trách nhiệm: Hiển thị tên người chịu trách nhiệm.
- Ngày yêu cầu: Hiển thị ngày yêu cầu bảo trì.
- Ngày dự kiến: Hiển thị ngày dự kiến thực hiện.

#### Phần thân
Nội dung báo cáo hiển thị các dòng dữ liệu dựa trên danh sách vật tư và danh sách kiểm tra của yêu cầu bảo trì:
- Danh mục vật tư: Hiển thị các dòng từ danh sách vật tư bao gồm:
    - Sản phẩm
    - Mô tả
    - Số lượng
    - Đơn vị tính
- Danh mục kiểm tra: Hiển thị các dòng từ danh sách kiểm tra bao gồm:
    - Tên danh mục kiểm tra
    - Trạng thái xác nhận
    - Mô tả

#### Phần cuối
Chưa xác định [?]

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Requested By | - | `doc.owner_user_id.name` | Cho biết người yêu cầu bảo trì. | Lấy từ trường tên người yêu cầu (doc.owner_user_id.name). | Người yêu cầu (doc.owner_user_id.name) | [Code] |
| Team | - | `doc.maintenance_team_id.name` | Cho biết nhóm bảo trì. | Lấy từ trường tên nhóm bảo trì (doc.maintenance_team_id.name). | Nhóm bảo trì (doc.maintenance_team_id.name) | [Code] |
| Equipment | - | `doc.equipment_id.name` | Cho biết thiết bị. | Lấy từ trường tên thiết bị (doc.equipment_id.name). | Thiết bị (doc.equipment_id.name) | [Code] |
| Responsible | - | `doc.user_id.name` | Cho biết người chịu trách nhiệm. | Lấy từ trường tên người chịu trách nhiệm (doc.id.user_id.name). | Người chịu trách nhiệm (doc.user_id.name) | [Code] |
| Request Date | - | `doc.request_date` | Ngày yêu cầu bảo trì. | Lấy từ trường ngày yêu cầu (doc.request_date). | Ngày yêu cầu (doc.request_date) | [Code] |
| Scheduled Date | - | `doc.schedule_date` | Ngày dự kiến. | Lấy từ trường ngày dự kiến (doc.schedule_date). | Ngày dự kiến (doc.schedule_date) | [Code] |
| (trường) | - | `line.product_id.name` | Tên sản phẩm. | Lấy từ trường tên sản phẩm (line.product_id.name). | Tên sản phẩm (line.product_id.name) | [Code] |
| (trường) | - | `line.description` | Mô tả sản phẩm. | Lấy từ trường mô tả (line.description). | Mô tả sản phẩm (line.description) | [Code] |
| (trường) | - | `line.quantity` | Cho biết số lượng vật tư. | Lấy từ trường quantity (line.quantity) của dòng vật tư. | Số lượng vật tư (line.quantity) | [Code] |
| (trường) | - | `line.uom_id.name` | Cho biết đơn vị tính. | Lấy từ trường uom_id (line.uom_id.name) của dòng vật tư. | Đơn vị tính (line.uom_id.name) | [Code] |
| (trường) | - | `line.name` | Cho biết tên danh mục kiểm tra. | Lấy từ trường name (line.name) của dòng danh mục kiểm tra. | Tên danh mục kiểm tra (line.name) | [Code] |
| (trường) | - | `line.is_ok` | Cho biết trạng thái xác nhận. | Lấy từ trường is_ok (line.is_ok) của dòng danh mục kiểm tra. | Trạng thái xác nhận (line.is__ok) | [Code] |
| (trường) | - | `line.note` | Cho biết ghi chú của danh mục kiểm tra. | Lấy từ trường ghi chú của danh mục kiểm tra. | Ghi chú của danh mục kiểm tra (line.note) | [Code] |
| (trường) | - | `doc.name` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Requested By | Team | Equipment | Responsible | Request Date | Scheduled Date | Tên sản phẩm | Mô tả sản phẩm | Số lượng vật tư | Đơn vị tính | Tên danh mục kiểm tra | Trạng thái xác nhận | Ghi chú của danh mục kiểm tra |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nguyễn Văn A | Team A | Máy nén khí | Trần Văn B | 01/01/2024 | 05/01/2024 | Lọc dầu | Thay thế định kỳ | 2 | Cái | Kiểm tra áp suất | Đạt | Không có |
| Nguyễn Văn A | Team A | Máy nén khí | Trần Văn B | 01/01/2024 | 05/01/2024 | Dầu máy | Thay mới | 10 | Lít | Kiểm tra rò rỉ | Đạt | Không có |
| Nguyễn Văn A | Team A | Máy nén khí | Trần Văn B | 01/01/2024 | 05/01/2024 | Bulông | Cố định | 50 | Cái | Kiểm tra độ chặt | Chưa đạt | Cần thay thế |

Phép tính kiểm tra:
Số lượng vật tư (2) + Số lượng vật tư (10) + Số lượng vật tư (50) = 62

> **Lưu ý:** Các số liệu trên là số liệu minh họa để mô tả cách hiển thị dữ liệu trên báo cáo.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Requested By lấy từ đâu?
Lấy từ trường tên người yêu cầu (doc.owner_user_id.name). Nguồn: Người yêu cầu. Xem mục 7.

#### Cột Team lấy từ đâu?
Lấy từ trường tên nhóm bảo trì (doc.maintenance_team_id.name). Nguồn: Nhóm bảo trì. Xem mục 7.

#### Cột Equipment lấy từ đâu?
Lấy từ trường tên thiết bị (doc.equipment_id.name). Nguồn: Thiết bị. Xem mục 7.

#### Cột Responsible lấy từ đâu?
Lấy từ trường tên người chịu trách nhiệm (doc.id.user_id.name). Nguồn: Người chịu trách nhiệm. Xem mục 7.

#### Cột Request Date lấy từ đâu?
Lấy từ trường ngày yêu cầu (doc.request_date). Nguồn: Ngày yêu cầu. Xem mục 7.

#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
