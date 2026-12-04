---
title: Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Chủ Đầu Tư
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: deliverable_payment_plan:action_output_dashboard
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Chủ Đầu Tư

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.1.1.0, source đọc được 17.0.1.0.6; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: Jobs → Đối tác → Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Chủ Đầu Tư.
- Ai mở được: Người dùng.
- Loại: Màn hình JS (client action).

## 1. Báo cáo dùng để làm gì
Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Chủ Đầu Tư được sử dụng để theo dõi và so sánh tiến độ sản lượng giữa kế hoạch và thực tế thi công của chủ đầu tư. Người quản lý dự án và bộ phận quản lý thi công sử dụng báo cáo này để kiểm soát khối lượng công việc. Dữ liệu báo cáo được lấy từ các chứng từ liên quan đến kế hoạch thanh toán và sản lượng thực tế của các hạng mục công việc.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Jobs → Đối tác → Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Chủ Đầu Tư | Người dùng |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình JS (client action). Người dùng có thể xem trực tiếp dữ liệu trên màn hình và thực hiện các thao tác xem báo cáo theo yêu cầu.

Chưa xác định [?] việc báo cáo có hỗ trợ xuất file PDF hoặc Excel hay không.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
| :--- | :--- | :--- | :--- |
| Đối tác khách hàng | Không chọn | Lọc theo `partner_id` của kế hoạch nếu loại hợp đồng là khách hàng | Lọc các dòng kế hoạch thuộc về đối tác khách hàng được chọn |
| Dự án | Không chọn | Lọc theo `project_id` của kế hoạch | Lọc các dòng kế hoạch thuộc về dự án được chọn |
| Đối tác thầu phụ | Không chọn | Lọc theo `partner_id` của kế hoạch nếu loại hợp đồng là thầu phụ | Lọc các dòng kế hoạch thuộc về đối tác thầu phụ được chọn |
| Hợp đồng khách hàng | Không chọn | Lọc theo `customer_contract_id` nếu loại hợp đồng là khách hàng | Lọc các dòng kế hoạch thuộc về các hợp đồng khách hàng được chọn |
| Hợp đồng thầu phụ | Không chọn | Lọc theo `subcontractor_contract_id` nếu loại hợp đồng là thầu phụ | Lọc các dòng kế hoạch thuộc về các hợp đồng thầu phụ được chọn |
| Tài khoản phân tích | Không chọn | Lọc các kế hoạch có `subcontractor_contract_id` nằm trong danh sách các đơn mua hàng có phân bổ cho tài khoản phân tích được chọn | Lọc các dòng kế hoạch dựa trên sự phân bổ tài khoản phân tích của đơn mua hàng |
| Từ ngày | Không chọn | Lọc các dòng kế hoạch có `from_date` lớn hơn hoặc bằng ngày bắt đầu | Lọc các dòng kế hoạch trong khoảng thời gian từ ngày bắt đầu |
| Đến ngày | Không chọn | Lọc các dòng kế hoạch có `from_date` nhỏ hơn hoặc bằng ngày kết thúc | Lọc các dòng kế hoạch trong khoảng thời gian đến ngày kết thúc |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Chọn Đối tác khách hàng và chọn Hợp đồng khách hàng: Hệ thống lọc đồng thời các dòng kế hoạch thuộc về đối tác được chọn và các dòng thuộc về hợp đồng được chọn. Nếu một đối tác có nhiều hợp đồng hoặc một hợp đồng có nhiều đối tác liên quan, kết quả sẽ chỉ hiển thị những dòng thỏa mãn cả hai điều kiện. Kiểm tra xem đối tác và hợp đồng có khớp nhau trong dữ liệu kế hoạch hay không.
*   Chọn Đối tác thầu phụ và chọn Hợp đồng thầu phụ: Hệ thống lọc các dòng kế hoạch thuộc về đối tác thầu phụ được chọn và các dòng thuộc về hợp đồng thầu phụ được chọn. Kết quả hiển thị là giao điểm của hai điều kiện này. Hệ thống chỉ lọc nếu loại hợp đồng là thầu phụ.
*   Chọn Tài khoản phân tích và chọn Dự án: Hệ thống lọc các dòng kế hoạch dựa trên sự phân bổ tài khoản phân tích của đơn mua hàng và đồng thời lọc theo dự án được chọn. Việc lọc tài khoản phân tích dựa trên `subcontractor_contract_id` nằm trong danh sách các đơn mua hàng có phân bổ cho tài khoản đó. Đảm bảo đơn mua hàng đã được phân bổ đúng tài khoản trước khi lọc.
*   Chọn Từ ngày và Đến ngày: Hệ thống lọc các dòng kế hoạch có ngày bắt đầu (`from_date`) nằm trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc. Nếu chọn cả hai ngày nhưng không có dữ liệu nào nằm trong khoảng này, kết quả sẽ trống. Kiểm tra phạm vi ngày để bao quát đủ dữ liệu cần thiết.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bản kế hoạch thanh toán cho sản phẩm bàn giao (`deliverable.payment.plan`) và các dòng chi tiết của bản kế hoạch đó (`deliverable.payment.plan.line`).
*   Hệ thống lọc các bản kế hoạch dựa trên loại hợp đồng (Khách hàng hoặc Nhà thầu phụ), dự án, đối tác, hợp đồng cụ thể hoặc tài khoản phân tích, và chỉ lấy các bản kế hoạch ở trạng thái Xác nhận.
*   Các dòng chi tiết được lọc theo phạm vi ngày từ trường Ngày bắt đầu (`from_date`) dựa trên khoảng thời gian người dùng chọn.
*   Dữ liệu được nhóm theo thời gian dựa trên cấu hình chế độ đường cong S của công ty (theo tuần hoặc theo tháng).
*   Các dòng không thuộc các bản kế hoạch thỏa mãn điều kiện lọc hoặc nằm ngoài khoảng ngày được chọn sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Chủ Đầu Tư hiển thị dữ liệu tổng hợp về tiến độ và sản lượng của các hợp đồng dựa trên các bộ lọc về đối tác, dự án, nhà thầu phụ và tài khoản phân tích.

Báo cáo được chia thành các nhóm thông tin chính:
*   Thông tin hợp đồng: Bao gồm tên hợp đồng, thời gian thực hiện và tỷ lệ kế hoạch.
*   Số liệu sản lượng: Bao gồm giá trị kế hoạch, giá trị thực tế và các giá trị chênh lệch.
*   Số liệu tài chính: Bao gồm giá trị thanh toán thực tế, giá trị còn lại và giá trị đang thực hiện (WIP).

Thứ tự sắp xếp của các dòng trong báo cáo được xác định bởi các bộ lọc lựa chọn:
*   Đối tác khách hàng: Hiển thị các dòng thuộc loại hợp đồng khách hàng.
*   Đối tác nhà thầu phụ: Hiển thị các dòng thuộc loại hợp đồng nhà thầu phụ.
*   Dự án: Hiển thị các dòng thuộc dự án được chọn.
*   Tài khoản phân tích: Hiển thị các dòng thuộc tài khoản phân tích được chọn.

Các dòng tổng nằm ở cuối mỗi nhóm dữ liệu tương ứng với bộ lọc được chọn.

> **Lưu ý:** Khi xem ở chế độ cổng thông tin (portal view), dòng Kế hoạch của Chủ đầu tư sẽ bị ẩn và các dòng Thực tế sẽ bị cắt ngắn tại tuần hiện tại.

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
| Jobs → Đối tác → Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Chủ Đầu Tư | Người dùng |

## 12. Hỏi đáp
#### Vì sao báo cáo thiếu dòng khi chọn cả Đối tác khách hàng và Hợp đồng khách hàng?
Hệ thống lọc đồng thời cả hai điều kiện. Kết quả chỉ hiển thị các dòng kế hoạch thỏa mãn cả hai điều kiện đối tác và hợp đồng.

#### Vì sao báo cáo thiếu dòng khi chọn Tài khoản phân tích và Dự án?
Hệ thống lọc dựa trên sự phân bổ tài khoản phân tích của đơn mua hàng. Đảm bảo đơn mua hàng đã được phân bổ đúng tài khoản trước khi lọc.

#### Vì sao báo cáo thiếu dòng khi chọn Từ ngày và Đến ngày?
Hệ thống lọc các dòng kế hoạch có ngày bắt đầu nằm trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc. Nếu không có dữ liệu trong khoảng này, kết quả sẽ trống.

#### Vì sao báo cáo thiếu dòng khi chọn Đối tác thầu phụ và Hợp đồng thầu phụ?
Hệ thống lọc các dòng kế hoạch thuộc về đối tác thầu phụ và hợp đồng thầu phụ được chọn. Kết quả hiển thị là giao điểm của các điều kiện này và chỉ lọc nếu loại hợp đồng là thầu phụ.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
