---
title: Purchase Order & Blanket Order Union
linh_vuc: Mua hàng
loai: bao_cao
bao_cao: -
report_id: xb_purchase_requisition_request:purchase.order.requisition.union
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Purchase Order & Blanket Order Union

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để tổng hợp và so sánh dữ liệu giữa Đơn mua hàng và Yêu cầu mua hàng có thanh toán trước. Bộ phận mua hàng và kế toán sử dụng báo cáo này để theo dõi số dư còn lại của các đơn hàng và yêu cầu đang thực hiện. Dữ liệu được lấy từ các chứng từ Đơn mua hàng có trạng thái Đã đặt hàng hoặc Đã hoàn thành và Yêu cầu mua hàng có trạng thái Đang thực hiện với điều kiện có số dư thanh toán trước.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích dựa trên SQL view. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu từ đơn mua hàng (Purchase Order) có trạng thái là 'purchase' hoặc 'done', chưa được xuất hóa đơn (invoice_status != 'invoiced') và còn số dư thực tế (sh_amount_resisual > 0).
- Dữ liệu từ yêu cầu mua hàng (Purchase Requisition) có trạng thái là 'ongoing', có thiết lập thanh toán trước (is_create_adv_payment IS TRUE) và còn số dư thanh toán trước (adv_amount_residual > 0).
- Các dòng dữ liệu được gộp từ hai nguồn trên dựa trên các trường chung như tên, đối tác, ngày hạn định, tổng số tiền và số dư.
- Các dòng dữ liệu không thỏa mãn điều kiện trạng thái, điều kiện loại trừ hóa đơn hoặc điều kiện số dư dương tại mỗi nguồn sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [Code]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo hiển thị dữ liệu hợp nhất từ Đơn mua hàng và Yêu cầu mua hàng. Dữ liệu được chia thành các nhóm dựa trên trạng thái và số dư thực tế.

Báo cáo bao gồm các thông tin chính:
*   Đơn mua hàng: Lấy từ các đơn hàng có trạng thái là Đã đặt hàng hoặc Đã hoàn thành, chưa xuất hóa đơn và còn số dư tồn kho.
*   Yêu cầu mua hàng: Lấy từ các yêu cầu đang thực hiện, có thiết lập thanh toán trước và còn số dư thanh toán trước.

Thứ tự sắp xếp mặc định theo ngày hạn định. Các dòng tổng được hiển thị tại cuối mỗi nhóm dữ liệu.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Số hóa đơn/chứng từ | Reference | `name` | Số của đơn hàng hoặc yêu cầu mua hàng. | Lấy từ trường name. | Số hóa đơn/chứng từ (name) | [Code] |
| Đối tượng thụ hưởng | Partner | `partner_id` | Nhà cung cấp hoặc đối tác liên quan. | Lấy từ trường partner_id hoặc vendor_id tùy thuộc vào nguồn dữ liệu. | Đối tượng thụ hưởng (partner_id/vendor_id) | [Code] |
| Hạn chót TT | Deadline | `deadline` | [?] | Lấy từ trường date_order hoặc date_end. | Hạn chót TT (deadline) | [Code] |
| Số tiền | Amount | `amount` | Tổng số tiền của đơn hàng hoặc yêu cầu mua hàng. | Lấy từ trường amount_total. | Số tiền (amount) | [Code] |
| Số tiền còn lại | Residual Amount | `residual_amount` | Số tiền còn lại của đơn hàng hoặc yêu cầu mua hàng. | Lấy từ trường sh_amount_resisual của purchase_order hoặc adv_amount_residual của purchase_requisition. | Số tiền còn lại (sh_amount_resisual/adv_amount_residual) | [Code] |
| Tiền tệ | Currency | `currency_id` | Loại tiền tệ của đơn hàng hoặc yêu cầu mua hàng. | Lấy từ trường currency_id. | Tiền tệ (currency_id) | [Code] |
| Công ty | Company | `company_id` | Công ty quản lý đơn hàng hoặc yêu cầu mua hàng. | Lấy từ tiền trường company_id. | Công ty (company_id) | [Code] |
| Đơn mua hàng | Purchase Order | `purchase_id` | Mã định danh của đơn mua hàng. | Lấy từ trường id của purchase_order. | Đơn mua hàng (purchase_id) | [Code] |
| Hợp đồng mua hàng | Blanket Order | `requisition_id` | Cho biết hợp đồng mua hàng liên quan đến yêu cầu mua hàng. | Lấy từ trường requisition_id của bảng purchase_requisition. | Hợp đồng mua hàng (requisition_id) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Dòng tổng
Không có dòng tổng riêng.

Số dư đầu kỳ
Không có số dư đầu kỳ.

Số dư cuối kỳ
Không có số dư cuối kỳ.

## 9. Ví dụ
| Số hóa đơn/chứng từ | Đối tượng thụ hưởng | Hạn chót TT | Số tiền | Số tiền còn lại | Tiền tệ | Công ty | Đơn mua hàng | Hợp đồng mua hàng |
|---|---|---|---|---|---|---|---|---|
| PO001 | Nhà cung cấp A | 2023-12-31 | 1000 | 200 | VND | Công ty X | 1 | 10 |
| PR001 | Nhà cung cấp B | 2023-12-31 | 500 | 500 | USD | Công ty X | - | 20 |

Phép tính kiểm tra:
Số tiền (1000) - Số tiền còn lại (200) = 800 (Số tiền đã thanh toán).

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Số tiền lấy từ đâu?
Lấy từ trường amount_total. Nguồn: Số tiền (amount). Xem mục 7.

#### Cột Số tiền còn lại lấy từ đâu?
Lấy từ trường sh_amount_resisual của purchase_order hoặc adv_amount_residual của purchase_requisition. Nguồn: Số tiền còn lại. Xem mục 7.

#### Cột Số hóa đơn/chứng từ lấy từ đâu?
Lấy từ trường name. Nguồn: Số hóa đơn/chứng từ (name). Xem mục 7.

#### Cột Đối tượng thụ hưởng lấy từ đâu?
Lấy từ trường partner_id hoặc vendor_id tùy thuộc vào nguồn dữ liệu. Nguồn: Đối tượng thụ hưởng. Xem mục 7.

#### Cột Hạn chót TT lấy từ đâu?
Lấy từ trường date_order hoặc date_end. Nguồn: Hạn chót TT (deadline). Xem mục 7.

#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo không có số dư đầu kỳ?
Báo cáo không có số dư đầu kỳ.

#### Vì sao báo cáo không có số dư cuối kỳ?
Báo cáo không có số dư cuối kỳ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Mua hàng](../menus/mua_hang.md)
