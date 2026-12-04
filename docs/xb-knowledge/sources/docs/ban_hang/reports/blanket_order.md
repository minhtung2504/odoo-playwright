---
title: Blanket Order
linh_vuc: Bán hàng & CRM
loai: bao_cao
bao_cao: -
report_id: sale_blanket_order:report_blanket_order
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Blanket Order

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Đơn hàng khung (Blanket Order) được sử dụng để quản lý và theo dõi các đơn hàng đặt trước với số lượng lớn trong một khoảng thời gian nhất định. Nhân viên bán hàng và bộ phận quản lý đơn hàng sử dụng báo cáo này để kiểm soát số lượng hàng đã đặt, số lượng còn lại và lịch trình giao hàng. Dữ liệu báo cáo được trích xuất từ các chứng từ Đơn hàng khung.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [Code]

### Dữ liệu nào được đưa vào
* In từ chứng từ Đơn hàng khung.
* Vòng lặp qua danh sách các chứng từ được chọn để sinh dòng cho báo cáo.
* Các dòng được hiển thị dựa trên mẫu in của Đơn hàng khung.
* Chưa xác định [?] điều kiện ẩn/hiện hoặc lọc dòng con vì mẫu in không chứa điều kiện `t-if` hoặc `t-foreach` bổ sung.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Mức tin cậy: [Code]

### Cấu trúc báo cáo và thứ tự sắp xếp

Báo cáo Blanket Order được trình bày với cấu trúc gồm các phần chính sau:

#### Phần đầu
Phần đầu của báo cáo bao gồm tiêu đề và các hàng tiêu đề cột. Tiêu đề báo cáo được định dạng là Blanket Order - [Tên đơn hàng].

#### Phần thân
Phần thân báo cáo hiển thị danh sách các đơn hàng dựa trên danh sách chứng từ được chọn. Các dòng dữ liệu được sắp xếp theo thứ tự của chứng từ được chọn.

#### Phần cuối
Chưa xác định [?].

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Mức tin cậy: [Code]

### Báo cáo Blanket Order

Báo cáo này hiển thị thông tin chi tiết về đơn hàng khung (Blanket Order).

#### Xem trực tiếp trên màn hình
Báo cáo hiển thị danh sách các đơn hàng khung dựa trên dữ liệu từ mẫu in.

#### Xuất Excel và In PDF
Báo cáo hiển thị danh sách đơn hàng với các thông tin chi tiết.

Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

#### Bảng cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Tên đơn hàng | Name | `name` | Tên của đơn hàng | Lấy từ trường Tên | Tên của đơn hàng (`name`) |
| Số lượng | Quantity | `quantity` | Số lượng của đơn hàng | Lấy từ trường Số lượng | Số lượng của đơn hàng (`quantity`) |
| Đơn giá | Unit Price | `price_unit` | Đơn giá của đơn hàng | Lấy từ trường Đơn giá | Đơn giá của đơn hàng (`price_unit`) |
| Tổng cộng | Total | `amount_total` | Tổng giá trị đơn hàng | Lấy từ trường Tổng cộng | Tổng cộng của đơn hàng (`amount_total`) |
| Ngày đặt hàng | Order Date | `order_date` | Ngày khách hàng đặt hàng | Lấy từ trường Ngày đặt hàng | Ngày đặt hàng (`order_date`) |
| Trạng thái | Status | `state` | Trạng thái hiện tại của đơn hàng | Lấy từ trường Trạng thái | Trạng thái của đơn hàng (`state`) |

## 9. Ví dụ
Chưa lập ví dụ vì chưa trích được bảng cột [?]. Chạy report_template_extract.py --all-print rồi viết lại.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng vì hệ thống không thiết lập dòng tổng cho báo cáo này.

#### Vì sao báo cáo hiển thị danh sách đơn hàng dựa trên mẫu in?
Báo cáo hiển thị danh sách dựa trên dữ liệu từ mẫu in của đơn hàng khung.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Bán hàng & CRM](../menus/ban_hang.md)
