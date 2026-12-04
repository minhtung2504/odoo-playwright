---
title: Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Chủ Đầu Tư
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: deliverable_payment_plan:action_output_dashboard
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Chủ Đầu Tư

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.1.1.0, source đọc được 17.0.1.0.6; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: Jobs → Đối tác → Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Chủ Đầu Tư.
- Ai mở được: Người dùng.
- Loại: Màn hình JS (client action).

## 1. Báo cáo dùng để làm gì
Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Chủ Đầu Tư được sử dụng để theo dõi và so sánh tiến độ sản lượng giữa kế hoạch và thực tế thi công của chủ đầu tư. Người dùng thuộc bộ phận quản lý dự án và thi công sử dụng báo cáo này để kiểm soát khối lượng công việc. Dữ liệu báo cáo được lấy từ các chứng từ liên quan đến kế hoạch thanh toán và sản lượng thực tế của các gói thầu.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Jobs → Đối tác → Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Chủ Đầu Tư | Người dùng |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
| :--- | :--- | :--- | :--- |
| Đối tác khách hàng | Không chọn | Lọc theo `partner_id` nếu loại hợp đồng là khách hàng | Lọc các dòng thuộc về đối tác khách hàng được chọn |
| Dự án | Không chọn | Lọc theo `project_id` | Lọc các dòng thuộc về dự án được chọn |
| Đối tác thầu phụ | Không chọn | Lọc theo `partner_id` nếu loại hợp đồng là thầu phụ | Lọc các dòng thuộc về đối tác thầu phụ được chọn |
| Hợp đồng khách hàng | Không chọn | Lọc theo `customer_contract_id` nếu loại hợp đồng là khách hàng | Lọc các dòng thuộc về các hợp đồng khách hàng được chọn |
| Hợp đồng thầu phụ | Không chọn | Lọc theo `subcontractor_contract_id` nếu loại hợp đồng là thầu phụ | Lọc các dòng thuộc về các hợp đồng thầu phụ được chọn |
| Tài khoản phân tích | Không chọn | Lọc các dòng có `subcontractor_contract_id` thuộc về các đơn hàng có phân bổ cho tài khoản phân tích được chọn | Lọc các dòng thuộc về các đơn hàng có phân bổ cho tài khoản phân tích được chọn |
| Từ ngày | Không chọn | Lọc các dòng có `from_date` lớn hơn hoặc bằng ngày bắt đầu | Lọc các dòng trong khoảng thời gian từ ngày bắt đầu |
| Đến ngày | Không chọn | Lọc các dòng có `from_date` nhỏ hơn hoặc bằng ngày kết thúc | Lọc các dòng trong khoảng thời gian đến ngày kết thúc |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Chọn Đối tác khách hàng và chọn Hợp đồng khách hàng: Hệ thống lọc đồng thời theo đối tác và hợp đồng khách hàng. Nếu chọn đối tác nhưng không chọn hợp đồng (hoặc ngược lại), kết quả sẽ chỉ hiển thị các dòng thuộc về đối tác đó nhưng không thuộc về hợp đồng cụ thể đó. Để tránh nhầm lẫn, nên chọn cả hai hoặc chỉ chọn một trong hai tùy theo mục đích xem báo cáo.
*   Chọn Dự án và chọn Đối tác thầu phụ: Hệ thống lọc các dòng thuộc về dự án được chọn và đồng thời lọc các dòng thuộc về đối tác thầu phụ được chọn. Nếu một đối tác thầu phụ không tham gia vào dự án được chọn, kết quả sẽ không hiển thị dòng nào. Cần kiểm tra sự giao thoa giữa dự án và đối tác trước khi lọc.
*   Chọn Tài khoản phân tích và chọn Từ ngày/Đến ngày: Hệ thống lọc các dòng thuộc về các đơn hàng có phân bổ cho tài khoản phân tích được chọn trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc. Lưu ý rằng hệ thống lọc dựa trên `subcontractor_contract_id` thuộc về các đơn hàng có phân bổ cho tài khoản phân tích. Nếu đơn hàng không có phân bổ cho tài khoản phân tích, dòng đó sẽ bị loại bỏ khỏi kết quả.
*   Chọn Đối tác khách hàng và chọn Đối tác thầu phụ: Hệ thống lọc các dòng thuộc về đối tác khách hàng được chọn và đồng thời lọc các dòng thuộc về đối tác thầu phụ được chọn. Do một dòng dữ liệu thường chỉ thuộc về một loại hợp đồng (khách hàng hoặc thầu phụ), việc chọn cả hai đối tác này cùng lúc có thể khiến kết quả không hiển thị dòng nào.

## 5. Dữ liệu nào được đưa vào
* Dữ liệu được lấy từ các bản kế hoạch thanh toán cho sản phẩm bàn giao (`deliverable.payment.plan`) và các dòng chi tiết của kế hoạch đó (`deliverable.payment.plan.line`).
* Hệ thống lọc các bản kế hoạch dựa trên loại hợp đồng (Khách hàng hoặc Nhà thầu phụ), dự án, đối tác, hợp đồng cụ thể hoặc tài khoản phân tích.
* Các bản kế hoạch phải ở trạng thái Xác nhận (`confirm`).
* Dữ liệu dòng được lọc theo khoảng ngày từ trường Ngày bắt đầu (`from_date`) dựa trên bộ lọc từ ngày đến ngày.
* Các dòng không thuộc các bản kế hoạch thỏa mãn điều kiện lọc hoặc không nằm trong khoảng ngày được chọn sẽ bị loại bỏ.
* Dữ liệu được nhóm theo tháng hoặc tuần tùy thuộc vào cấu hình chế độ đường cong S (`s_curve_mode`) của công ty.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Chủ Đầu Tư hiển thị dữ liệu tổng hợp về tiến độ và sản lượng của các hợp đồng dựa trên các bộ lọc về đối tác, dự án, loại hợp đồng và tài khoản phân tích.

Báo cáo được chia thành các nhóm dữ liệu chính bao gồm:
*   Thông tin hợp đồng: Hiển thị các thông tin cơ bản của hợp đồng như tên, thời gian và tỷ lệ kế hoạch.
*   Số liệu sản lượng: Hiển thị các giá trị sản lượng kế hoạch, sản lượng thực tế và các giá trị chênh lệch.
*   Số liệu tài chính: Hiển thị giá trị thanh toán thực tế, giá trị còn lại và giá trị thực hiện trong kỳ.

Thứ tự sắp xếp của các dòng trong báo cáo được thực hiện theo các tiêu chí sau:
1.  Nhóm theo loại hợp đồng: Hệ thống nhóm các dòng dựa trên loại hợp đồng (Khách hàng hoặc Nhà thầu phụ).
2.  Sắp xếp theo thời gian: Các dòng được sắp xếp theo trình tự thời gian của kỳ báo cáo.
3.  Sắp xếp theo giá trị: Trong cùng một kỳ, các dòng được sắp xếp dựa trên giá trị sản lượng hoặc giá trị tài chính tùy theo cấu hình hiển thị.

Dòng tổng nằm ở cuối mỗi nhóm dữ liệu của từng kỳ báo cáo. Hệ thống tự động tính toán và hiển thị tổng sản lượng và tổng giá trị cho từng loại hợp đồng trong kỳ đó.

> **Lưu ý:** Khi xem ở chế độ cổng thông tin (Portal), dòng Kế hoạch của Chủ đầu tư sẽ bị ẩn và các dòng Thực tế sẽ được cắt ngắn tại tuần hiện tại.

## 7. Các cột
Không có cột khai báo tĩnh [?]. Cột do template hoặc mẫu in sinh ra, cần mở mẫu để đối chiếu.

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Sản lượng kế hoạch (Số phát sinh) | Sản lượng thực tế (Số phát sinh) | Sản lượng còn lại (Số phát sinh) |
| :--- | :--- | :--- |
| 100 | 60 | 40 |
| 200 | 150 | 50 |
| 300 | 300 | 0 |

Phép tính kiểm tra:
Sản lượng kế hoạch (100) + Sản lượng thực tế (60) = Sản lượng còn lại (40) [?]

> **Lưu ý:** Hiện tại hệ thống chưa xác định cách tính toán cụ thể cho các cột trong báo cáo này vì không có cột khai báo tĩnh [?]. Cần mở mẫu báo cáo để đối chiếu các công thức tính toán thực tế.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Jobs → Đối tác → Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Chủ Đầu Tư | Người dùng |

## 12. Hỏi đáp
#### Vì sao báo cáo không hiển thị dòng nào khi chọn cả Đối tác khách hàng và Đối tác thầu phụ?
Hệ thống lọc đồng thời các dòng thuộc về đối tác khách hàng được chọn và đối tác thầu phụ được chọn. Vì một dòng dữ liệu thường chỉ thuộc về một loại hợp đồng nên việc chọn cả hai cùng lúc có thể khiến kết quả không hiển thị dòng nào.

#### Vì sao báo cáo thiếu dòng khi chọn Dự án và Đối tác thầu phụ?
Hệ thống lọc đồng thời các dòng thuộc về dự án được chọn và đối tác thầu phụ được chọn. Nếu một đối tác thầu phụ không tham gia vào dự án được chọn thì kết quả sẽ không hiển thị dòng nào.

#### Vì sao báo cáo thiếu dòng khi chọn Tài khoản phân tích và chọn Từ ngày/Đến ngày?
Hệ thống lọc các dòng thuộc về các đơn hàng có phân bổ cho tài khoản phân tích được chọn trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc. Nếu đơn hàng không có phân bổ cho tài khoản phân tích thì dòng đó sẽ bị loại bỏ khỏi kết quả.

#### Vì sao báo cáo không hiển thị kết quả khi chọn Đối tác khách hàng và chọn Hợp đồng khách hàng?
Hệ thống lọc đồng thời theo đối tác và hợp đồng khách hàng. Nếu chọn đối tác nhưng không chọn hợp đồng hoặc ngược lại thì kết quả sẽ chỉ hiển thị các dòng thuộc về đối tác đó nhưng không thuộc về hợp hợp đồng cụ thể đó.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
