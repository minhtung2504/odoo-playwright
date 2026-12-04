---
title: Purchase Order & Blanket Order Union
linh_vuc: Mua hàng
loai: bao_cao
bao_cao: -
report_id: xb_purchase_requisition_request:purchase.order.requisition.union
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Purchase Order & Blanket Order Union

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Purchase Order & Blanket Order Union dùng để tổng hợp và so sánh số dư giữa Đơn mua hàng và Yêu cầu mua hàng có kế hoạch thanh toán trước. Bộ phận Mua hàng sử dụng báo cáo này để theo dõi các khoản còn lại chưa thanh toán từ các đơn hàng và yêu cầu mua hàng. Dữ liệu báo cáo được lấy từ các chứng từ Đơn mua hàng (Purchase Order) và Yêu cầu mua hàng (Purchase Requisition) có trạng thái đang thực hiện hoặc đã hoàn thành và còn số dư thanh toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích (SQL view). Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu lấy từ chứng từ Đơn mua hàng (`purchase.order`) và Yêu cầu mua hàng (`purchase.requisition`).
*   Điều kiện chọn dòng cho Đơn mua hàng: trạng thái là Đã đặt hàng hoặc Đã hoàn thành, trạng thái hóa đơn không phải là Đã lập hóa đơn, và số tiền còn lại (`sh_amount_resisual`) lớn hơn 0.
*   Điều kiện chọn dòng cho Yêu cầu mua hàng: trạng thái là Đang thực hiện, có thiết lập thanh toán trước (`is_create_adv_payment`), và số tiền còn lại (`adv_amount_residual`) lớn hơn 0.
*   Dòng dữ liệu của Yêu cầu mua hàng được lấy với giá trị âm tại trường ID để phục vụ việc hiển thị hoặc tính toán trong báo cáo.
*   Dữ liệu được nhóm theo công ty và loại tiền tệ.
*   Các dòng có trạng thái không thuộc danh sách cho phép hoặc có số dư bằng 0 sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách hợp nhất giữa Đơn mua hàng và Yêu cầu mua hàng. Dữ liệu bao gồm các đơn hàng có số dư còn lại lớn hơn 0 và chưa được xuất hóa đơn.

Báo cáo chia thành hai nhóm chính dựa trên nguồn dữ liệu:
*   Đơn mua hàng: Hiển thị các đơn hàng có trạng thái là Đã đặt hàng hoặc Đã hoàn thành và chưa được xuất hóa đơn.
*   Yêu cầu mua hàng: Hiển thị các yêu cầu mua hàng đang thực hiện có thiết lập thanh toán trước và còn số dư thanh toán trước.

Thứ tự sắp xếp mặc định theo thời hạn (`deadline`). Các dòng tổng không được hiển thị trong báo cáo này.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Số hóa đơn/chứng từ | Reference | `name` | [?] | [?] | [?] | [?] |
| Đối tượng thụ hưởng | Partner | `partner_id` | [?] | [?] | [?] | [?] |
| Hạn chót TT | Deadline | `deadline` | [?] | [?] | [?] | [?] |
| Số tiền | Amount | `amount` | [?] | [?] | [?] | [?] |
| Số tiền còn lại | Residual Amount | `residual_amount` | [?] | [?] | [?] | [?] |
| Tiền tệ | Currency | `currency_id` | [?] | [?] | [?] | [?] |
| Công ty | Company | `company_id` | [?] | [?] | [?] | [?] |
| Đơn mua hàng | Purchase Order | `purchase_id` | [?] | [?] | [?] | [?] |
| Hợp đồng mua hàng | Blanket Order | `requisition_id` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Dòng tổng
Không có dòng tổng riêng.

Số dư đầu kỳ
Không có số dư đầu kỳ.

Số dư cuối kỳ
Không có số dư cuối kỳ.

## 9. Ví dụ
| Số hóa đơn/chứng từ | Đối tượng thụ hưởng | Hạn chót TT | Đơn mua hàng | Hợp đồng mua hàng | Số tiền | Số tiền còn lại | Tiền tệ | Công ty |
|---|---|---|---|---|---|---|---|---|
| PO/001 | Nhà cung cấp A | 2024-12-31 | PO/001 | - | 1000 | 200 | USD | Công ty X |
| PO/002 | Nhà cung cấp B | 2024-12-31 | PO/002 | REQ/001 | 500 | 0 | USD | Công ty X |
| PO/003 | Nhà cung cấp A | 2025-01-15 | PO/003 | REQ/002 | 1000 | 1000 | USD | Công ty X |

Kiểm tra phép tính:
Số tiền (1000) - Số tiền còn lại (200) = Số tiền đã thanh toán (800) (Số liệu minh họa).

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Vì sao báo cáo không có dòng tổng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này.

#### Vì sao báo cáo không có số dư đầu kỳ và cuối kỳ?
Báo cáo này không hiển thị số dư đầu kỳ và cuối kỳ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Mua hàng](../menus/mua_hang.md)
