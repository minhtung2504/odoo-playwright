# Đánh giá hiện trạng: kho_san_xuat

<!-- model:compute_cost_price -->
### compute.cost.price

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:compute_cost_price -->

<!-- model:stock_location -->
### Địa điểm kho

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:stock_location -->

<!-- model:stock_lot -->
### Lô/sê-ri

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KHO-008 | Hệ thống sử dụng quyền hệ thống để truy cập cấu hình chính sách tuần tự của lô hàng. | Việc sử dụng quyền hệ thống tại đây là cần thiết để đảm bảo quyền truy cập cấu hình hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/kho_san_xuat/stock_lot.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-KHO-009 | Trường Thiết bị liên quan không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/kho_san_xuat/stock_lot.md#trường) | Giữ nguyên. |
| HT-KHO-010 | Trường Thiết bị không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/kho_san_xuat/stock_lot.md#trường) | Giữ nguyên. |
| HT-KHO-011 | Trường Bảo trì được định nghĩa nhưng không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/kho_san_xuat/stock_lot.md#trường) | cần hỏi khách |
| HT-KHO-012 | Trường Mô tả hóa đơn không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/kho_san_xuat/stock_lot.md#trường) | Giữ nguyên. |
<!-- /model:stock_lot -->

<!-- model:stock_picking_type -->
### Kiểu giao nhận

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KHO-013 | Trường Dự án không xuất hiện trên giao diện người dùng vì trường này chỉ được định nghĩa trong mã nguồn. | Việc thiếu trường trên giao diện không ảnh hưởng đến tính năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/kho_san_xuat/stock_picking_type.md#trường) | Giữ nguyên vì trường này vẫn được sử dụng trong logic xử lý nội bộ. |
<!-- /model:stock_picking_type -->

<!-- model:stock_rule -->
### Quy tắc tồn kho

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:stock_rule -->

<!-- model:stock_warehouse -->
### Kho

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KHO-014 | ... | ... | Trung bình | ... | [Hồ sơ kỹ thuật](../../_tech/kho_san_xuat/stock_warehouse.md#chuỗi-hàm-và-ghi-đè) | ... |
| HT-KHO-015 | Hệ thống cho phép người dùng có quyền hệ thống truy cập vào dữ liệu kho hàng khi có sự hiện diện của biến ngữ cảnh cho phép hiển thị người dùng kho hàng. | Việc sử dụng quyền hệ thống chỉ diễn ra khi điều kiện ngữ cảnh được thỏa mãn. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/kho_san_xuat/stock_warehouse.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi được thiết kế có chủ đích. |
| HT-KHO-016 | Hệ thống cho phép người dùng có quyền quản trị hệ thống có thể xem được danh sách các kho hàng tại các công ty khác khi có sự hiện diện của cấu hình cho phép hiển thị. | Việc sử dụng quyền hệ thống giúp truy cập dữ liệu mà không bị giới hạn bởi quy trình phân quyền chuẩn của Odoo. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/kho_san_xuat/stock_warehouse.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
<!-- /model:stock_warehouse -->

<!-- model:mrp_production -->
### mrp.production

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:mrp_production -->

<!-- model:maintenance_request -->
### Yêu cầu Bảo trì

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KHO-017 | Trường Lot/Serial không hiển thị trên giao diện người dùng. | Người dùng không thể nhìn thấy thông tin lô hàng trên yêu cầu bảo trì. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/kho_san_xuat/maintenance_request.md#trường) | Giữ nguyên vì trường này chỉ dùng để lưu trữ dữ liệu liên quan đến thiết bị. |
| HT-KHO-018 | Trường Mã đơn hàng chưa xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/kho_san_xuat/maintenance_request.md#trường) | Giữ nguyên. |
| HT-KHO-019 | Trường Loại hình lấy hàng không xuất hiện trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/kho_san_xuat/maintenance_request.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý nội bộ hoặc các view chưa được quét. |
<!-- /model:maintenance_request -->

<!-- model:product_catalog_mixin -->
### Mixin danh mục sản phẩm

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:product_catalog_mixin -->
