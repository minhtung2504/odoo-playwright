# Đánh giá hiện trạng: mua_hang

<!-- model:product_supplierinfo -->
### Bảng giá nhà cung cấp

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:product_supplierinfo -->

<!-- model:purchase_requisition_line -->
### Dòng yêu cầu mua hàng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-MH-001 | Trường Tiền tệ không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để phục vụ tính toán và lưu trữ dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/mua_hang/purchase_requisition_line.md#trường) | Giữ nguyên vì trường này được thiết lập để tự động cập nhật từ yêu cầu mua hàng. |
<!-- /model:purchase_requisition_line -->

<!-- model:purchase_amendment -->
### purchase.amendment

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:purchase_amendment -->

<!-- model:material_requisition -->
### Đăng ký văn phòng phẩm

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:material_requisition -->

<!-- model:vendor_bill_ocr_request -->
### Yêu cầu OCR hóa đơn nhà cung cấp

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-037 | Hệ thống kiểm tra sự hiện diện của khóa API cho tích hợp ChatGPT trước khi cho phép sử dụng tính năng AI. | Việc sử dụng quyền hệ thống để đọc cấu hình hệ thống là cần thiết để kiểm tra điều kiện cấu hình. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/mua_hang/vendor_bill_ocr_request.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn cho việc kiểm tra cấu hình hệ thống. |
| HT-KT-038 | Hệ thống sử dụng quyền hệ thống để tìm kiếm hóa đơn đầu vào từ nhà cung cấp được đồng bộ hóa, truy xuất dữ liệu hóa đơn điện tử và các dịch vụ liên quan. | Việc sử dụng quyền hệ thống giúp truy xuất dữ liệu hóa đơn đầu vào. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/mua_hang/vendor_bill_ocr_request.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-KT-039 | Hệ thống sử dụng quyền hệ thống để truy cập cấu hình tích hợp ChatGPT và lấy thông tin mô hình ngôn ngữ. | Việc sử dụng quyền hệ thống là cần thiết để đọc cấu hình hệ thống và đảm bảo tính toàn vẹn của dữ liệu cấu hình. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/mua_hang/vendor_bill_ocr_request.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
<!-- /model:vendor_bill_ocr_request -->

<!-- model:product_return_reason -->
### Lý do trả hàng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-MH-002 | Trường Số lượng sản phẩm không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/mua_hang/product_return_reason.md#trường) | Giữ nguyên. |
| HT-MH-003 | Trường Stock Moves không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/mua_hang/product_return_reason.md#trường) | cần hỏi khách |
<!-- /model:product_return_reason -->

<!-- model:purchase_order -->
### Đơn mua hàng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-S-008 | Hệ thống thay thế hoàn toàn phương thức tạo hóa đơn từ đơn hàng mua vì hàng hóa bị bỏ qua khi lập hóa đơn theo từng dòng sản phẩm. Logic chuẩn của Odoo bị bỏ qua để thực hiện việc lập hóa đơn từ trình điều khiển chuyển hàng thay vì từ đơn hàng mua. | - | Cao | Code | [Hồ sơ kỹ thuật](../../_tech/mua_hang/purchase_order.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là thay đổi hành vi chuẩn có lý do rõ ràng. |
<!-- /model:purchase_order -->

<!-- model:purchase_order_line -->
### Chi tiết mua hàng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-S-019 | Hệ thống có 5 tầng ghi đè chức năng ghi dữ liệu cho dòng hàng hóa, nhưng chỉ tầng cuối cùng và các tầng nó gọi super mới có hiệu lực. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/mua_hang/purchase_order_line.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là thay đổi hành vi chuẩn có ý đồ và có lý do rõ. |
| HT-S-021 | Hệ thống tự động tạo dòng sản phẩm trên đơn hàng mua khi phát hiện sự khác biệt về số lượng định mức và chưa có dòng sản phẩm nào cho sự khác biệt này trên đơn hàng mua. | Đảm bảo dữ liệu đơn hàng mua được cập nhật đầy đủ và chính xác theo yêu cầu nghiệp vụ. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/mua_hang/purchase_order_line.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là logic nghiệp vụ riêng biệt và không ảnh hưởng đến các chức năng chuẩn của Odoo. |
| HT-S-022 | Hệ thống sử dụng quyền hệ thống để truy vấn danh lịch sử dòng ngân sách khi tính toán các dòng ngân sách liên quan. | Hệ thống truy vấn toàn bộ dữ liệu ngân sách mà không phụ thuộc vào quyền truy cập của người dùng. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/mua_hang/purchase_order_line.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
<!-- /model:purchase_order_line -->
