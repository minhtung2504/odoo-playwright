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
Báo cáo dùng để in yêu cầu bảo trì thiết bị nhằm cung cấp thông tin chi tiết về việc yêu cầu sửa chữa, bảo trì hoặc thay thế linh kiện. Nhân viên quản lý tài sản và bộ phận kỹ thuật sử dụng báo cáo này để theo dõi tiến độ thực hiện, danh mục vật tư cần thiết và các bước kiểm tra an toàn. Dữ liệu được trích xuất từ các chứng từ yêu cầu bảo trì.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   In từ mẫu yêu cầu bảo trì.
*   Mỗi yêu cầu bảo trì được chọn sẽ sinh ra các dòng tương ứng với danh sách vật tư và danh sách kiểm tra.
*   Mẫu in hiển thị các thông tin cơ bản của yêu cầu bảo trì bao gồm người yêu cầu, nhóm bảo trì, thiết bị, người chịu trách nhiệm, ngày yêu cầu và ngày dự kiến.
*   Dòng con của vật tư được lọc từ danh sách vật tư (`material_ids`) và dòng con của danh sách kiểm tra được lọc từ danh sách kiểm tra (`checklist_ids`).

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị các thông tin chung của yêu cầu bảo trì bao gồm:
- Người yêu cầu
- Nhóm
- Thiết bị
- Người chịu trách nhiệm
- Ngày yêu cầu
- Ngày dự kiến

Các thông tin này được trình bày trong các hàng tiêu đề cố định.

#### Phần thân
Báo cáo hiển thị danh sách các thành phần liên quan đến yêu cầu bảo trì, bao gồm:
- Danh sách sản phẩm: Hiển thị tên sản phẩm, mô tả, số lượng và đơn vị tính.
- Danh sách kiểm tra: Hiển thị tên danh mục kiểm tra, trạng thái xác nhận và ghi chú.

Các dòng dữ liệu được hiển thị theo thứ tự của các chứng từ được chọn.

#### Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Chưa lập ví dụ vì chưa trích được bảng cột [?]. Chạy report_template_extract.py --all-print rồi viết lại.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có bộ lọc?
Báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo không có dòng tổng riêng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
