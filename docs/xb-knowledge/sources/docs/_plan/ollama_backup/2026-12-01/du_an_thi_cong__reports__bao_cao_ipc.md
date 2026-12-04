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
Báo cáo IPC được sử dụng để tổng hợp và trình bày thông tin thanh toán giữa các bên liên quan trong dự án thi công. Báo cáo này phục vụ cho bộ phận quản lý dự án và các bên liên quan để kiểm soát tiến độ thanh toán và khối lượng công việc đã hoàn thành. Dữ liệu báo cáo được trích xuất từ các chứng từ thanh toán giữa các bên liên quan.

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
Các dòng con được sắp xếp theo thứ tự giảm dần của trình tự và ID.
Các thông tin về Dự án, Tài khoản phân tích, Kỹ sư hiện trường, Người phê duyệt, Ngày lập, Loại IPC, Người chịu trách nhiệm và Quản lý dự án được hiển thị trong báo cáo.
Các thông tin về Sản phẩm, Mô tả, Đơn hàng, Đơn vị tính, Số lượng, Đơn giá và Thành tiền được hiển thị trong bảng chi tiết.
Các giá trị về Số tiền IPC hiện tại, Số tiền đã nghiệm thu trước đó, Số tiền nghiệm thu lũy kế, Số tiền giữ lại, Số tiền thu hồi tạm ứng và Số tiền phải thanh toán thực tế được hiển thị ở phần cuối báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo IPC hiển thị thông tin chi tiết về các chứng chỉ thanh toán giữa kỳ trong dự án thi công.

#### Phần đầu
Phần đầu của báo cáo hiển thị các thông tin chung của chứng từ bao gồm:
- Dự án
- Tài khoản phân tích
- Kỹ sư hiện trường
- Người phê duyệt
- Ngày
- Loại IPC
- Người chịu trách nhiệm
- Quản lý dự án

Các thông tin này được trình bày trong các hàng riêng biệt trước khi vào bảng chi tiết.

#### Phần thân
Phần thân của báo cáo hiển thị bảng chi tiết các hạng mục công việc với 7 cột:
- Sản phẩm
- Mô tả
- Lệnh làm việc
- Đơn vị tính
- Số lượng
- Đơn giá
- Thành tiền

Dữ liệu trong bảng được sắp xếp theo thứ tự của danh mục khối lượng công việc (BOQ), ưu tiên thứ tự lớn trước và ID nhỏ trước.

#### Phần cuối
Phần cuối của báo cáo hiển thị các thông tin tổng hợp về số tiền:
- Số tiền IPC hiện tại
- Số tiền đã nghiệm thu trước đó
- Số tiền nghiệm thu lũy kế
- Số tiền giữ lại
- Khấu trừ tạm ứng
- Số tiền phải thanh toán thuần

Các dòng này hiển thị tổng hợp dựa trên dữ liệu của chứng từ được chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Product | Product | - | Cho biết sản phẩm. | Lấy từ trường sản phẩm (product_id.display_name). | Tên sản phẩm (product_id.display_name) | [Code] |
| Description | Description | - | Cho biết mô tả. | Lấy từ trường mô tả (description). | Mô tả (description) | [Code] |
| Job Order | Job Order | - | Cho biết lệnh sản xuất. | Lấy từ trường lệnh sản xuất (custom_task_id.name). | Lệnh sản xuất (custom_task_id.name) | [Code] |
| UOM | UOM | - | Cho biết đơn vị tính. | Lấy từ trường đơn vị tính (uom_id.name). | Đơn vị tính (uom_id.name) | [Code] |
| Qty | Qty | - | Số lượng thực hiện. | Lấy từ trường quantity (line.quantity). | Số lượng (line.quantity) | [Code] |
| Unit Price | Unit Price | - | Đơn giá. | Lấy từ trường unit_price (line.unit_price). | Đơn giá (line.unit_price) | [Code] |
| Subtotal | Subtotal | - | Thành tiền. | Lấy từ trường total_amount (line.total_amount). | Thành tiền (line.total_amount) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo IPC được sử dụng để theo dõi và quản lý các sản phẩm và đơn vị tính trong quá trình thực hiện lệnh sản xuất.

#### Xem báo cáo trên màn hình
Người dùng có thể xem báo cáo trực tiếp trên giao diện hệ thống để kiểm tra nhanh các thông tin về sản phẩm, mô tả, lệnh sản xuất và số lượng thực hiện.

#### Xuất báo cáo
Hệ thống hỗ trợ xuất báo cáo dưới dạng In chứng từ và Xuất Excel. Các báo cáo này hiển thị đầy đủ thông tin về đơn giá, thành tiền và đơn vị tính của từng dòng sản phẩm.

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo IPC.

| Product | Description | Job Order | UOM | Qty | Unit Price | Subtotal |
|---|---|---|---|---|---|---|
| Sản phẩm A | Mô tả A | JO-001 | Cái | 10 | 100 | 1000 |
| Sản phẩm B | Mô tả B | JO-001 | Mét | 5 | 200 | 1000 |
| Sản phẩm C | Mô tả C | JO-002 | Cái | 2 | 500 | 1000 |

Phép tính kiểm tra: 10 * 100 = 1000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Product lấy từ đâu?
Lấy từ trường sản phẩm (product_id.display_name). Nguồn: Tên sản phẩm. Xem mục 7.

#### Cột Description lấy từ đâu?
Lấy từ trường mô tả (description). Nguồn: Mô tả (description). Xem mục 7.

#### Cột Job Order lấy từ đâu?
Lấy từ trường lệnh sản xuất (custom_task_id.name). Nguồn: Lệnh sản xuất. Xem mục 7.

#### Cột UOM lấy từ đâu?
Lấy từ trường đơn vị tính (uom_id.name). Nguồn: Đơn vị tính. Xem mục 7.

#### Cột Qty lấy từ đâu?
Lấy từ trường quantity (line.quantity). Nguồn: Số lượng. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng. Hệ thống in báo cáo theo chứng từ đang chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
