# Đánh giá hiện trạng: ban_hang

<!-- model:sale_order -->
### Đơn mua hàng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-BH-001 | Hệ thống sử dụng tham chiếu cứng đến giao diện đơn đặt hàng đăng ký gói dịch vụ để mở cửa sổ hiển thị sau khi thực hiện hành động làm mới đơn hàng. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ban_hang/sale_order.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì hành vi này là cần thiết để điều hướng người dùng đến đúng giao diện sau khi thực hiện hành động làm mới. |
| HT-BH-002 | Hệ thống mở cửa sổ đơn hàng đăng ký khi thực hiện hành động nâng cấp đơn hàng. Hệ thống tự động chuẩn bị giá trị mặc định cho các trường thông tin trên đơn hàng đăng ký khi thực hiện hành động lặp lại. | Việc sử dụng tham chiếu cứng đến giao diện đơn hàng đăng ký xác định hành vi mở đúng giao diện và gán giá trị mặc định chính xác. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ban_hang/sale_order.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
<!-- /model:sale_order -->

<!-- model:sale_amendment -->
### sale.amendment

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:sale_amendment -->

<!-- model:sale_blanket_order_wizard -->
### sale.blanket.order.wizard

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-BH-003 | Trường Đơn hàng khung không có trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ban_hang/sale_blanket_order_wizard.md#trường) | Giữ nguyên vì trường này được sử dụng để lưu trữ dữ liệu nội bộ cho wizard. |
| HT-BH-004 | Trường Đơn hàng mua hàng không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ban_hang/sale_blanket_order_wizard.md#trường) | Giữ nguyên vì trường này được định nghĩa trong mã nguồn nhưng không có trên giao diện. |
<!-- /model:sale_blanket_order_wizard -->

<!-- model:sale_blanket_order_wizard_line -->
### sale.blanket.order.wizard.line

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-BH-005 | Trường **Wizard ID** không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ban_hang/sale_blanket_order_wizard_line.md#trường) | cần hỏi khách |
| HT-BH-006 | Trường Sản phẩm và Đơn vị tính được định nghĩa nhưng không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với các trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ban_hang/sale_blanket_order_wizard_line.md#trường) | Giữ nguyên vì trường này không có trên view nào. |
| HT-BH-007 | Trường Phân bổ phân tích không xuất hiện trên giao diện người dùng. | Việc thiếu trường này trên giao diện không ảnh hưởng đến tính toán và dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ban_hang/sale_blanket_order_wizard_line.md#trường) | cần hỏi khách |
| HT-BH-008 | Trường Sản phẩm không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường Sản phẩm trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ban_hang/sale_blanket_order_wizard_line.md#trường) | Giữ nguyên vì trường này được định nghĩa với thuộc tính liên quan đến dòng sản phẩm của đơn hàng khung. |
<!-- /model:sale_blanket_order_wizard_line -->
