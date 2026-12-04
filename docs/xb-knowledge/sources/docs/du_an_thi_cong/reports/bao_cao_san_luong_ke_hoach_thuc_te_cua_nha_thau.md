---
title: Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Nhà Thầu
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: deliverable_payment_plan:action_output_dashboard_subcontract
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Nhà Thầu

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.1.1.0, source đọc được 17.0.1.0.6; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: Jobs → Đối tác → Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Nhà Thầu.
- Ai mở được: Người dùng.
- Loại: Màn hình JS (client action).

## 1. Báo cáo dùng để làm gì
Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Nhà Thầu được sử dụng để theo dõi và so sánh khối lượng công việc giữa kế hoạch đề ra và thực tế thi công của các nhà thầu phụ. Bộ phận quản lý dự án và quản lý thi công sử dụng báo cáo này để kiểm soát tiến độ và khối lượng nghiệm thu. Dữ liệu báo cáo được tổng hợp từ các chứng từ kế hoạch thanh toán và dữ liệu sản lượng thực tế của nhà thầu.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Jobs → Đối tác → Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Nhà Thầu | Người dùng |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo (client action). Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
| :--- | :--- | :--- | :--- |
| Đối tác khách hàng | Không chọn | Lọc theo `partner_id` của hợp đồng khách hàng | Lọc các dòng dữ liệu thuộc về đối tác khách hàng được chọn |
| Dự án | Không chọn | Lọc theo `project_id` của kế hoạch | Lọc các dòng dữ liệu thuộc về dự án được chọn |
| Đối tác nhà thầu | Không chọn | Lọc theo `partner_id` của hợp đồng nhà thầu | Lọc các dòng dữ liệu thuộc về đối tác nhà thầu được chọn |
| Hợp đồng khách hàng | Không chọn | Lọc theo `customer_contract_id` | Lọc các dòng dữ liệu thuộc về các hợp đồng khách hàng được chọn |
| Hợp đồng nhà thầu | Không chọn | Lọc theo `subcontractor_contract_id` | Lọc các dòng dữ liệu thuộc về các hợp đồng nhà thầu được chọn |
| Tài khoản phân tích | Không chọn | Lọc theo `analytic_distribution` (tìm kiếm ID tài khoản trong chuỗi phân bổ) | Lọc các dòng dữ liệu có phân bổ cho tài khoản phân tích được chọn |
| Từ ngày | Không chọn | Lọc theo `from_date` lớn hơn hoặc bằng ngày bắt đầu | Lọc các dòng dữ liệu trong khoảng thời gian từ ngày bắt đầu |
| Đến ngày | Không chọn | Lọc theo `from_date` nhỏ hơn hoặc bằng ngày kết thúc | Lọc các dòng dữ liệu trong khoảng thời gian đến ngày kết thúc |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Chọn Dự án nhưng không chọn Đối tác nhà thầu: Hệ thống sẽ hiển thị tất cả các dòng dữ liệu thuộc về dự án được chọn cho mọi nhà thầu. Để xem đúng nhà thầu thực hiện cho dự án đó, cần chọn thêm Đối tác nhà thầu.
*   Chọn Đối tác nhà thầu nhưng không chọn Dự án: Hệ thống sẽ hiển thị tất cả các dòng dữ liệu của nhà thầu đó trên mọi dự án. Để xem đúng dự án nhà thầu đang thực hiện, cần chọn thêm Dự án.
*   Chọn Hợp đồng khách hàng nhưng không chọn Hợp đồng nhà thầu: Hệ thống sẽ hiển thị tất cả các dòng dữ liệu thuộc về hợp đồng khách hàng đó cho mọi nhà thầu. Để xem đúng nhà thầu thực hiện cho hợp đồng khách hàng, cần chọn thêm Hợp đồng nhà thầu.
*   Chọn Tài khoản phân tích nhưng không chọn Dự án: Hệ thống sẽ hiển thị tất cả các dòng dữ liệu có phân bổ cho tài khoản phân tích đó trên mọi dự án. Để xem đúng dự án có sử dụng tài khoản phân tích đó, cần chọn thêm Dự án.

## 5. Dữ liệu nào được đưa vào
* Lấy dữ liệu từ các bản kế hoạch thanh toán (`deliverable.payment.plan`) và các dòng kế hoạch thanh toán (`deliverable.payment.plan.line`).
* Các bản kế hoạch được lọc theo loại hợp đồng (`type`), chế độ đường cong (`s_curve_mode`), và trạng thái phải là Xác nhận (`confirm`).
* Dòng phát sinh được lọc theo các điều kiện tùy chọn:
    * Hợp đồng khách hàng: lọc theo ID đối tác khách hàng (`customer_partner_id`) hoặc danh sách ID hợp đồng khách hàng (`customer_contract_ids`).
    * Hợp đồng nhà thầu: lọc theo ID đối tác nhà thầu (`subcontractor_partner_id`) hoặc danh sách ID hợp đồng nhà thầu (`subcontractor_contract_ids`).
    * Dự án: lọc theo ID dự án (`project_id`).
    * Tài khoản phân tích: lọc các bản kế hoạch có chứa tài khoản phân tích được chọn (`analytic_account_id`).
* Dòng phát sinh được lọc trong khoảng ngày từ `date_from` đến `date_to` dựa trên trường ngày bắt đầu (`from_date`).
* Các dòng không thuộc trạng thái Xác nhận hoặc không nằm trong khoảng ngày lựa chọn sẽ bị loại bỏ.
* Dữ liệu được nhóm theo tháng hoặc tuần tùy thuộc vào cấu hình chế độ đường cong (`s_curve_mode`) của công ty.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Nhà Thầu hiển thị dữ liệu tổng hợp về tiến độ và sản lượng của các hợp đồng. Báo cáo được chia thành các khối dữ liệu chính bao gồm: thông tin hợp đồng, sản lượng kế hoạch, sản lượng thực tế và các chỉ số đánh giá (phần trăm hoàn thành, giá trị vượt tiến độ, giá trị chậm trễ).

Dữ liệu được sắp xếp theo thứ tự các cột thông tin từ trái sang phải:
1. Thông tin định danh (Đối tác, Dự án, Nhà thầu, Hợp đồng, Tài khoản phân tích).
2. Thông tin kế hoạch (Số lượng kế hoạch, Phần trăm kế hoạch).
3. Thông tin thực tế (Số lượng thực tế, Giá trị thanh toán thực tế, Giá trị còn lại).
4. Chỉ số đánh giá (Phần trăm hoàn thành, Giá trị vượt tiến độ, Giá trị chậm trễ).

Các dòng tổng nằm ở cuối mỗi nhóm dữ liệu hoặc cuối báo cáo tùy thuộc vào bộ lọc được chọn. Hệ thống hiển thị các dòng tổng để người dùng dễ dàng theo dõi tổng sản lượng của từng đối tác hoặc dự án.

> **Lưu ý:** Khi xem ở chế độ cổng thông tin (Portal), dòng Kế hoạch của Nhà đầu tư sẽ bị ẩn và các dòng Thực tế sẽ được cắt ngắn tại tuần hiện tại.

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
| Jobs → Đối tác → Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Nhà Thầu | Người dùng |

## 12. Hỏi đáp
#### Vì sao báo cáo thiếu dòng khi chọn Dự án nhưng không chọn Đối tác nhà thầu?
Hệ thống hiển thị tất cả các dòng dữ liệu thuộc về dự án được chọn cho mọi nhà thầu. Người dùng cần chọn thêm Đối tác nhà thầu để xem đúng nhà thầu thực hiện cho dự án đó.

#### Vì sao báo cáo hiển thị quá nhiều dòng khi chọn Đối tác nhà thầu nhưng không chọn Dự án?
Hệ thống hiển thị tất cả các dòng dữ liệu của nhà thầu đó trên mọi dự án. Người dùng cần chọn thêm Dự án để xem đúng dự án nhà thầu đang thực hiện.

#### Vì sao báo cáo hiển thị các dòng dữ liệu thuộc về hợp đồng khách hàng nhưng không cho biết nhà thầu nào thực hiện?
Hệ thống hiển thị tất cả các dòng dữ liệu thuộc về hợp đồng khách hàng đó cho mọi nhà thầu. Người dùng cần chọn thêm Hợp đồng nhà thầu để xem đúng nhà thầu thực hiện cho hợp đồng hàng khách hàng.

#### Vì sao báo cáo hiển thị các dòng dữ liệu có phân bổ cho tài khoản phân tích nhưng không cho biết dự án nào sử dụng?
Hệ thống hiển thị tất cả các các dòng dữ liệu có phân bổ cho tài khoản phân tích đó trên mọi dự án. Người dùng cần chọn thêm Dự án để xem đúng dự án có sử dụng tài khoản giả phân tích đó.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
