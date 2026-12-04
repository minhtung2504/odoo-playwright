---
title: Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Nhà Thầu
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: deliverable_payment_plan:action_output_dashboard_subcontract
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Nhà Thầu

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.1.1.0, source đọc được 17.0.1.0.6; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: Jobs → Đối tác → Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Nhà Thầu.
- Ai mở được: Người dùng.
- Loại: Màn hình JS (client action).

## 1. Báo cáo dùng để làm gì
Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Nhà Thầu được sử dụng để theo dõi và so sánh tiến độ sản lượng giữa kế hoạch đề ra và thực tế thi công của các nhà thầu phụ. Người quản lý dự án và bộ phận quản lý thi công sử dụng báo cáo này để kiểm soát khối lượng công việc và đánh giá hiệu suất của nhà thầu. Dữ liệu báo cáo được lấy từ các chứng từ liên quan đến kế hoạch thanh toán và sản lượng của nhà thầu.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Jobs → Đối tác → Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Nhà Thầu | Người dùng |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
| :--- | :--- | :--- | :--- |
| Đối tác khách hàng | Không chọn | Lọc theo ID đối tác khách hàng | Lọc các kế hoạch thuộc về đối tác khách hàng được chọn |
| Dự án | Không chọn | Lọc theo ID dự án | Lọc các kế hoạch thuộc về dự án được chọn |
| Đối tác nhà thầu | Không chọn | Lọc theo ID đối tác nhà thầu | Lọc các kế hoạch thuộc về đối tác nhà thầu được chọn |
| Hợp đồng khách hàng | Không chọn | Lọc theo danh sách ID hợp đồng khách hàng | Lọc các kế hoạch thuộc về các hợp đồng khách hàng được chọn |
| Hợp đồng nhà thầu | Không chọn | Lọc theo danh sách ID hợp đồng nhà thầu | Lọc các kế hoạch thuộc về các hợp đồng nhà thầu được chọn |
| Tài khoản phân tích | Không chọn | Lọc theo ID tài khoản phân tích | Lọc các kế hoạch có liên quan đến tài khoản phân tích được chọn |
| Từ ngày | Không chọn | Lọc các dòng kế hoạch có ngày bắt đầu (`from_date`) lớn hơn hoặc bằng ngày chọn | Lọc dòng phát sinh trong khoảng thời gian từ ngày chọn |
| Đến ngày | Không chọn | Lọc các dòng kế hoạch có ngày bắt đầu (`from_date`) nhỏ hơn hoặc bằng ngày chọn | Lọc dòng phát sinh trong khoảng thời gian đến ngày chọn |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Chọn Dự án và Đối tác nhà thầu: Hệ thống lọc các kế hoạch thuộc về dự án được chọn và đồng thời thuộc về đối tác nhà thầu được chọn. Kiểm tra xem một dự án có thuộc nhiều nhà thầu khác nhau hay không để tránh bỏ sót dữ liệu.
*   Chọn Hợp đồng khách hàng và Hợp đồng nhà thầu: Hệ thống lọc các kế hoạch thuộc về danh sách hợp đồng khách hàng được chọn và danh sách hợp đồng nhà thầu được chọn. Việc chọn cả hai sẽ chỉ hiển thị các kế hoạch thuộc về cả hai loại hợp đồng này.
*   Chọn Tài khoản phân tích và Từ ngày/Đến ngày: Hệ thống lọc các kế hoạch có liên quan đến tài khoản phân tích được chọn và có ngày bắt đầu nằm trong khoảng thời gian từ ngày chọn đến ngày chọn. Tài khoản phân tích được chọn phải có dữ liệu phát sinh trong khoảng thời gian này để hiển thị kết quả.

## 5. Dữ liệu nào được đưa vào
Dữ liệu nào được đưa vào báo cáo:

*   Dữ liệu được lấy từ các bản kế hoạch thanh toán (`deliverable.payment.plan`) và các dòng kế hoạch thanh toán (`deliverable.payment.plan.line`).
*   Các bản kế hoạch được lọc theo loại hợp đồng (`type`), chế độ đường cong (`s_curve_mode`), và trạng thái phải là Xác nhận (`confirm`).
*   Dòng dữ liệu được lọc theo các điều kiện sau:
    *   Nếu chọn hợp đồng khách hàng: lọc theo danh sách ID hợp đồng khách hàng.
    *   Nếu chọn hợp đồng nhà thầu: lọc theo danh sách ID hợp đồng nhà thầu.
    *   Nếu chọn dự án: lọc theo ID dự án.
    *   Nếu chọn tài khoản phân tích: lọc các bản kế hoạch có liên quan đến tài khoản phân tích được chọn.
    *   Nếu chọn đối tác khách hàng: lọc theo ID đối tác khách hàng (khi loại hợp đồng là khách hàng).
    *   Nếu chọn đối tác nhà thầu: lọc theo ID đối tác nhà thầu.
*   Dòng dữ liệu được lọc theo khoảng ngày từ trường Ngày từ (`from_date`) dựa trên giá trị chọn từ `date_from` và `date_to`.
*   Dữ liệu được nhóm theo thời gian dựa trên cấu hình chế độ đường cong của công ty:
    *   Nếu là tuần: nhóm theo ngày.
    *   Nếu là tháng: nhóm theo tháng.
*   Các dòng không thuộc các bản kế hoạch thỏa mãn điều kiện lọc hoặc không nằm trong khoảng ngày được chọn sẽ bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Nhà Thầu hiển thị dữ liệu tổng hợp về tiến độ và sản lượng của các hợp đồng. Báo cáo được chia thành các khối dữ liệu chính bao gồm: thông tin hợp đồng, sản lượng kế hoạch, sản lượng thực tế và các chỉ số đánh giá độ trễ hoặc vượt tiến độ.

Thứ tự sắp xếp của các dòng trong báo cáo được quy định như sau:
- Dòng thông tin hợp đồng: Hiển thị các thông tin cơ bản của hợp đồng được chọn.
- Dòng sản lượng kế hoạch: Hiển thị giá trị kế hoạch dựa trên cấu hình loại hợp đồng và chế độ đường cong S.
- Dòng sản lượng thực tế: Hiển thị giá trị thực tế tính đến thời điểm hiện tại.
- Dòng tổng: Nằm ở cuối mỗi nhóm dữ liệu để tổng hợp các giá trị sản lượng và thanh toán.

Các dòng dữ liệu được sắp xếp theo thứ tự thời gian hoặc theo mã hợp đồng tùy thuộc vào bộ lọc người dùng lựa chọn.

> **Lưu ý:** Hệ thống tự động xác định chế độ đường cong S (theo tháng hoặc theo tuần) và đơn vị tính dựa trên cấu hình của công ty để hiển thị dữ liệu sản lượng chính xác.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Sản lượng kế hoạch (Số lượng) | Sản lượng thực tế (Số lượng) | Sản lượng còn lại (Số lượng) |
| :--- | :--- | :--- |
| 100 | 80 | 20 |
| 50 | 50 | 0 |
| 200 | 150 | 50 |

Kiểm tra phép tính:
100 + 80 = 180 (không khớp với công thức Sản lượng còn lại)
*Lưu ý: Do dữ kiện chưa xác định [?] công thức tính toán cụ thể cho các cột, các con số trên chỉ mang tính chất minh họa cho cấu trúc bảng.*

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Jobs → Đối tác → Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Nhà Thầu | Người dùng |

## 12. Hỏi đáp
#### Vì sao báo cáo thiếu dòng khi chọn cả Dự án và Đối tác nhà thầu?
Hệ thống lọc các kế hoạch thuộc về dự án được chọn và đồng thời thuộc về đối tác nhà thầu được chọn. Kiểm tra xem một dự án có thuộc nhiều nhà thầu khác nhau hay không để tránh bỏ sót dữ liệu.

#### Vì sao báo cáo thiếu dòng khi chọn cả Hợp đồng khách hàng và Hợp đồng nhà thầu?
Việc chọn cả hai sẽ chỉ hiển thị các kế hoạch thuộc về cả hai loại hợp đồng này.

#### Vì sao báo cáo thiếu dòng khi chọn Tài khoản phân tích và Từ ngày/Đến ngày?
Tài khoản phân tích được chọn phải có dữ liệu phát sinh trong khoảng thời gian từ ngày chọn đến ngày chọn để hiển thị kết quả.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
