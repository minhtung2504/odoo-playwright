# Đánh giá hiện trạng: he_thong_cntt

<!-- model:workflow_config -->
### Cấu hình quy trình

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-CNTT-001 | Hệ thống sử dụng quyền hệ thống để tính toán số lượng bản ghi liên quan cho cấu hình quy trình làm việc. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/he_thong_cntt/workflow_config.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
<!-- /model:workflow_config -->

<!-- model:db_backup_configure -->
### db.backup.configure

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-CNTT-002 | Hệ thống kiểm tra quyền truy cập của người dùng thực hiện việc sao lưu dữ liệu. Hệ thống chỉ cho phép người dùng có quyền tương đương với người chạy tác vụ tự động (cron job) thực hiện thao tác này. | Việc kiểm tra này đảm bảo an toàn dữ liệu và ngăn chặn hành vi trái phép từ các tài khoản không đủ quyền. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/he_thong_cntt/db_backup_configure.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cơ chế bảo mật quan trọng cho chức năng sao lưu. |
| HT-CNTT-003 | Hệ thống sử dụng quyền hệ thống để lấy URL cơ sở từ cấu hình hệ thống. | Việc sử dụng quyền hệ thống ở đây là cần thiết để truy cập dữ liệu cấu hình hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/he_thong_cntt/db_backup_configure.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-CNTT-004 | Hệ thống sử dụng quyền hệ thống để lấy cấu hình và thực hiện hành động lấy mã xác thực Google Drive. | Việc sử dụng quyền hệ thống là cần thiết để truy cập thông các tham số cấu hình hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/he_thong_cntt/db_backup_configure.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn cho các chức năng liên quan đến cấu hình hệ thống. |
<!-- /model:db_backup_configure -->

<!-- model:extract_mixin -->
### extract.mixin

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-CNTT-005 | Hệ thống sử dụng quyền hệ thống để truy cập cấu hình API Key và Model ID của dịch vụ ChatGPT. | Việc sử dụng quyền hệ thống là cần thiết để bảo vệ cấu hình hệ thống và đảm bảo quyền truy cập đến dịch vụ bên ngoài. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/he_thong_cntt/extract_mixin.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn để bảo vệ cấu hình hệ thống. |
| HT-CNTT-006 | Trường Trạng thái trích xuất không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không hiển thị trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/he_thong_cntt/extract_mixin.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho logic xử lý nội bộ. |
| HT-CNTT-007 | Trường Có thể hiển thị nút gửi không xuất hiện trên bất kỳ giao diện nào. | Trường này không ảnh hưởng đến dữ liệu hoặc quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/he_thong_cntt/extract_mixin.md#trường) | Giữ nguyên vì trường này được tính toán dựa trên trạng thái trích xuất và có thể được sử dụng để ẩn hiện nút gửi trong các giao diện tùy chỉnh sau này. |
<!-- /model:extract_mixin -->

<!-- model:report_template_config -->
### Cấu hình Mẫu Báo cáo

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-CNTT-008 | Trường Parameter không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/he_thong_cntt/report_template_config.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý nội bộ. |
| HT-CNTT-009 | Trường Style không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/he_thong_cntt/report_template_config.md#trường) | Giữ nguyên. |
<!-- /model:report_template_config -->

<!-- model:mail_activity_type -->
### Loại hoạt động

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-CNTT-010 | Trường Không gian làm việc không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/he_thong_cntt/mail_activity_type.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm. |
<!-- /model:mail_activity_type -->
