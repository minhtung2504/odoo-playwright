# Đánh giá hiện trạng: master_data

<!-- model:res_partner -->
### Liên hệ

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:res_partner -->

<!-- model:administrative_region -->
### Vùng hành chính

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:administrative_region -->

<!-- model:basemodel_masterdata_modify_inherit -->
### basemodel.masterdata.modify.inherit

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:basemodel_masterdata_modify_inherit -->

<!-- model:company_property -->
### company.property

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-MD-001 | Trường Thông báo sinh nhật nhân viên không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/company_property.md#trường) | Giữ nguyên vì trường này không có trên view nào. |
| HT-MD-002 | Trường Quản lý nhân sự không xuất hiện trên bất kỳ giao diện nào. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/company_property.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm hoặc báo cáo. |
| HT-MD-003 | Trường Dữ liệu không gian làm việc gốc không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/company_property.md#trường) | Giữ nguyên vì trường này được định nghĩa để phục vụ các trường liên quan đến không gian làm việc nhưng không hiển thị trên giao diện. |
| HT-MD-004 | Trường Loại đơn hàng khung được định nghĩa nhưng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/company_property.md#trường) | Giữ nguyên vì trường này không có trên view nào. |
<!-- /model:company_property -->

<!-- model:partner_field_required -->
### Trường đối tác bắt buộc

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-MD-005 | Trường Tên không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/partner_field_required.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong quy trình nghiệp vụ nội bộ hoặc các view khác chưa được quét. |
| HT-MD-006 | Trường Mã không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/partner_field_required.md#trường) | Giữ nguyên. |
| HT-MD-007 | Trường Sequence không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/partner_field_required.md#trường) | cần hỏi khách |
| HT-MD-008 | Trường Active không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường Active trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/partner_field_required.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho trình xử lý logic nội bộ. |
<!-- /model:partner_field_required -->

<!-- model:product_category -->
### Nhóm sản phẩm

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-MD-009 | Hệ thống tự động gán mã số thứ tự cho Danh mục sản phẩm khi người dùng tạo mới nếu mã số thứ tự chưa được cung cấp và đã có mã định danh. | Đảm bảo tính liên tục của mã số thứ tự trong quy trình tạo danh mục. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/product_category.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là thay đổi hành vi chuẩn để phục vụ quy trình nghiệp vụ. |
| HT-MD-010 | Hệ thống sử dụng quyền hệ thống để tạo mã định danh cho danh mục sản phẩm khi mã ngắn của danh mục được cập nhật. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/product_category.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi thay đổi logic nghiệp vụ của Xboss. |
| HT-MD-011 | Hệ thống sử dụng quyền hệ thống để lấy thông tin đội bảo trì mặc định từ cấu hình hệ thống. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/product_category.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-MD-012 | Trường Mã quy tắc tạo mã không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ phục vụ việc tạo mã tự động. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/product_category.md#trường) | Giữ nguyên. |
<!-- /model:product_category -->

<!-- model:product_product -->
### Biến thể Sản phẩm

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:product_product -->

<!-- model:ir_model -->
### Mô hình

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-MD-013 | Hệ thống sử dụng quyền hệ thống để truy vấn danh sách các mô hình có cấu hình theo dõi tùy chỉnh và lấy danh sách các trường được chọn. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/ir_model.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cấu hình hệ thống và việc truy vấn cần quyền hệ xác định [?]. |
| HT-MD-014 | Hệ thống sử dụng quyền hệ thống để truy vấn dữ liệu cấu hình của các trường được theo dõi, đảm bảo lấy được đầy đủ thông tin cấu hình mà không bị giới hạn bởi quyền truy cập của người dùng. | Việc sử dụng quyền hệ thống ở đây là cần thiết để truy vấn các bảng cấu hình hệ thống, tránh việc người dùng không thấy được các trường cần thiết. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/ir_model.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn của Odoo khi xử lý cấu hình hệ thống. |
| HT-MD-015 | Trường Abstract không xuất hiện trên bất kỳ giao diện nào trong hệ thống. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/ir_model.md#trường) | Giữ nguyên. |
<!-- /model:ir_model -->

<!-- model:ir_config_parameter -->
### ir.config_parameter

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-MD-016 | Hệ thống sử dụng quyền hệ thống để truy vấn các cấu hình liên quan đến tùy chọn hiển thị của giao diện web, bao gồm giới hạn số lượng bản ghi, giới hạn số lượng trường, và các thiết lập liên quan đến việc hiển thị thêm nội dung. | Việc sử dụng quyền hệ thống đảm bảo hệ thống có thể đọc được các cấu hình này ngay cả khi người dùng không có quyền truy cập trực cả tiếp. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/ir_config_parameter.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn để đảm bảo hệ thống có thể truy vấn cấu hình hệ thống. |
<!-- /model:ir_config_parameter -->
