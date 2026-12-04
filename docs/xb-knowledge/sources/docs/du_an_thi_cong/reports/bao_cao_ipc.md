---
title: Báo cáo IPC
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: ipc_interim_payment_certificates_odoo:action_report_construction_ipc
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Báo cáo IPC

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo IPC được sử dụng để tổng hợp và trình bày thông tin nghiệm thu công việc giữa các bên liên quan trong dự án thi công. Báo cáo này phục vụ cho bộ phận quản lý dự án và các bên liên quan để theo dõi tiến độ thanh toán và khối lượng công việc đã hoàn thành. Dữ liệu báo cáo được trích xuất từ các chứng từ nghiệm thu công việc (IPC).

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo IPC được in từ chứng từ IPC.
Mỗi chứng từ được chọn sẽ sinh ra các dòng dựa trên danh sách các dòng trong đơn hàng.
Các dòng con được sắp xếp theo thứ tự giảm dần của số thứ tự và ID.
Các thông tin như Dự án, Tài khoản phân tích, Kỹ sư hiện trường, Người phê duyệt, Ngày, Loại IPC, Người chịu trách nhiệm và Quản lý dự án được hiển thị trong mẫu in.
Các thông tin về Sản phẩm, Mô tả, Đơn hàng, Đơn vị tính, Số lượng, Đơn giá và Thành tiền được hiển thị trong bảng chi tiết.
Các giá trị tổng hợp bao gồm Số tiền IPC hiện tại, Số tiền đã nghiệm thu trước đó, Số tiền nghiệm thu lũy kế, Số tiền giữ lại, Số tiền thu hồi tạm ứng và Số tiền phải thanh toán thực tế được hiển thị ở cuối báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị các thông tin định danh của chứng từ bao gồm:
- Dự án
- Tài khoản phân tích
- Kỹ sư hiện trường
- Người phê duyệt
- Ngày
- Loại IPC
- Người chịu trách nhiệm
- Quản lý dự án

Các thông tin này được trình bày trong các hàng đơn lẻ trước khi vào bảng chi tiết.

#### Phần thân
Báo cáo hiển thị bảng chi tiết gồm 7 cột:
- Sản phẩm
- Mô tả
- Lệnh làm việc
- Đơn vị tính
- Số lượng
- Đơn giá
- Thành tiền

Dữ liệu trong bảng được sắp xếp theo thứ tự của danh mục khối lượng công việc (BOQ), ưu tiên thứ tự lớn trước và ID nhỏ trước.

#### Phần cuối
Báo cáo hiển thị các thông tin tổng hợp cuối cùng bao gồm:
- Số tiền IPC hiện tại
- Số tiền đã nghiệm thu trước đó
- Số tiền nghiệm thu lũy kế
- Số tiền giữ lại
- Khấu trừ tạm ứng
- Số tiền phải thanh toán thuần

Số liệu hiển thị tại đây được lấy từ các trường tổng hợp trên chứng từ.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Product | Product | - | Tên sản phẩm | Lấy từ tên hiển thị của sản phẩm | Tên sản phẩm (product_id.display_name) | [Code] |
| Description | Description | - | Mô tả sản phẩm | Lấy từ mô tả của dòng sản phẩm | Mô tả (description) | [Code] |
| Job Order | Job Order | - | Tên công việc | Lấy từ tên của công việc tùy chỉnh | Tên công việc (custom_task_id.name) | [Code] |
| UOM | UOM | - | Đơn vị tính | Lấy từ tên của đơn vị tính | Đơn vị tính (uom_id.name) | [Code] |
| Qty | Qty | - | Số lượng thực hiện. | Lấy từ trường quantity (line.quantity). | Số lượng (line.quantity) | [Code] |
| Unit Price | Unit Price | - | Đơn giá. | Lấy từ trường unit_price (line.unit_price). | Đơn giá (line.unit_price) | [Code] |
| Subtotal | Subtotal | - | Thành tiền. | Lấy từ trường total_amount (line.total_amount). | Thành tiền (line.total_amount) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo IPC được sử dụng để in chứng từ trong lĩnh vực Dự án & Thi công.

#### Cách xem báo cáo
Người dùng có thể xem báo cáo trực tiếp trên màn hình, xuất file PDF hoặc xuất file Excel.

#### Ví dụ số liệu minh họa
Bảng sau mô tả các dòng dữ liệu giả định cho báo cáo IPC.

| Product | Description | Job Order | UOM | Qty | Unit Price | Subtotal |
|---|---|---|---|---|---|---|
| Sản phẩm A | Mô tả A | Công việc 1 | Cái | 10 | 100 | 1000 |
| Sản phẩm B | Mô tả B | Công việc 1 | Cái | 5 | 200 | 1000 |
| Sản phẩm C | Mô tả C | Công việc 2 | Cái | 2 | 500 | 1000 |

Phép tính kiểm tra:
10 * 100 = 1000
5 * 200 = 1000
2 * 500 = 1000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Product lấy từ đâu?
Lấy từ tên hiển thị của sản phẩm. Nguồn: Tên sản phẩm. Xem mục 7.

#### Cột Description lấy từ đâu?
Lấy từ mô tả của dòng sản phẩm. Nguồn: Mô tả (description). Xem mục 7.

#### Cột Job Order lấy từ đâu?
Lấy từ tên của công việc tùy chỉnh. Nguồn: Tên công việc. Xem mục 7.

#### Cột UOM lấy từ đâu?
Lấy từ tên của đơn vị tính. Nguồn: Đơn vị tính. Xem mục 7.

#### Cột Qty lấy từ đâu?
Lấy từ trường quantity (line.quantity). Nguồn: Số lượng. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng. Hệ thống in báo cáo theo chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
