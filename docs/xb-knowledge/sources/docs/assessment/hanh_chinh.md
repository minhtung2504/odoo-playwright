# Đánh giá hiện trạng: hanh_chinh

<!-- model:action_approval_entry -->
### action.approval.entry

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-001 | Trường Phương thức không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường Phương thức. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/action_approval_entry.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc logic xử lý ngầm. |
| HT-HC-002 | Trường Hành động không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/action_approval_entry.md#trường) | Giữ nguyên. |
| HT-HC-003 | Trường Duyệt không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường Duyệt trên các màn hình hiện tại. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/action_approval_entry.md#trường) | Giữ nguyên vì trường này được sử dụng cho logic xử lý nội bộ và không nhất thiết phải hiển thị trên giao diện. |
| HT-HC-004 | Trường Group không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/action_approval_entry.md#trường) | Giữ nguyên vì trường này được dùng để liên kết với nhóm quyền hoặc quy tắc, nhưng không cần hiển thị trên giao diện. |
<!-- /model:action_approval_entry -->

<!-- model:action_approval_rule -->
### action.approval.rule

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-005 | Hệ thống tự động tìm kiếm loại hoạt động phê duyệt trong cấu hình hệ thống. Nếu không tìm thấy loại hoạt hiện có, hệ thống tự động tạo mới loại hoạt động với tên Grant Approval và biểu tượng dấu tích. | Việc tự động tạo mới đảm bảo quy trình phê duyệt luôn có loại hoạt động để sử dụng, tránh việc người dùng phải cấu hình thủ công. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/action_approval_rule.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cơ chế fallback để đảm bảo tính ổn định của quy trình phê duyệt. |
| HT-HC-006 | Hệ thống sử dụng quyền quản trị để kiểm tra quyền ghi trên bản ghi gốc và thực hiện các bước kiểm tra điều kiện phê duyệt. Việc sử dụng quyền quản trị giúp hệ thống truy cập dữ liệu để thực hiện các kiểm tra logic nghiệp vụ mà người dùng thông thường không có quyền xem thấy. | Việc sử dụng quyền quản trị là cần thiết để thực hiện các bước kiểm tra logic nghiệp vụ mà người dùng không có quyền xem thấy. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/action_approval_rule.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-HC-007 | Hệ thống sử dụng quyền hệ thống để kiểm tra quyền truy cập đọc của người dùng đối với mô hình dữ liệu yêu cầu. | Việc sử dụng quyền hệ thống đảm bảo người dùng chỉ xem được dữ liệu thuộc quyền hạn của họ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/action_approval_rule.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
<!-- /model:action_approval_rule -->

<!-- model:office_documentary -->
### Văn bản

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:office_documentary -->

<!-- model:office_documentary_type -->
### Loại tài liệu văn phòng

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:office_documentary_type -->

<!-- model:fleet_vehicle -->
### Phương tiện

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-008 | Trường Bookings không xuất hiện trên giao diện người dùng. | Người dùng không thể thấy hoặc tương tác với trường Bookings trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/fleet_vehicle.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc chưa được gán vào giao diện. |
<!-- /model:fleet_vehicle -->

<!-- model:appointment_appointment -->
### Cuộc hẹn

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-009 | Hệ thống sử dụng quyền hệ thống để truy cập thông tin người dùng khi gửi thông báo tự động cho trưởng nhóm khi tạo lịch hẹn. | Việc sử dụng quyền hệ thống ở đây là cần thiết để đảm bảo hệ thống có thể truy cập và xử lý thông ý tin nhắn cho trưởng nhóm. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/appointment_appointment.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi thay đổi logic chuẩn để phục vụ yêu cầu nghiệp vụ cụ thể. |
<!-- /model:appointment_appointment -->

<!-- model:approval_request_type -->
### Loại yêu cầu phê duyệt

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-010 | Hệ thống kiểm tra sự tồn tại của giao diện xem xét duyệt dựa trên tên định danh của giao diện. Nếu không tìm thấy giao diện theo tên định danh, hệ thống sẽ tìm kiếm giao diện có tên chứa chuỗi 'approval_view_' để hỗ trợ các phiên bản cũ hơn 17.0. | Việc giữ lại logic này đảm bảo tính tương thích với các phiên bản cũ và tránh lỗi khi không tìm thị mục. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/approval_request_type.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
<!-- /model:approval_request_type -->

<!-- model:xb_approval_request -->
### Yêu cầu phê duyệt

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-011 | Hệ thống sử dụng tham chiếu cứng đến loại hoạt động Todo để tạo hoạt động nhắc nhở cho bước phê duyệt. Việc sử dụng tham chiếu cứng có thể gây lỗi nếu loại hoạt động này bị xóa hoặc thay đổi trong hệ thống. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/xb_approval_request.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì logic xử lý nhắc nhở cho bước phê duyệt là chức năng nghiệp vụ riêng biệt của Xboss. |
<!-- /model:xb_approval_request -->

<!-- model:approval_request -->
### Yêu cầu phê duyệt

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-012 | Hệ thống kiểm tra quyền hạn của người dùng trước khi cho phép thực hiện hành động phê duyệt cưỡng ép. Người dùng không thuộc nhóm quyền phê duyệt thì không thể thực hiện hành động này. | Việc sử dụng tham chiếu cứng có thể gây khó khăn cho việc nâng cấp hoặc thay đổi cấu hình nhóm quyền trong tương lai. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/approval_request.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-HC-013 | Hệ thống kiểm tra quyền hạn của người dùng dựa trên nhóm quyền hạn của Cán bộ phê duyệt trước khi cho phép thực hiện hành động đặt trạng thái không hoàn thành. Việc sử dụng tham chiếu cứng đến nhóm quyền hạn này đảm bảo tính nhất quán trong việc kiểm tra quyền hạn. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/approval_request.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì logic kiểm tra quyền hạn đúng với mục tiêu nghiệp vụ. |
<!-- /model:approval_request -->

<!-- model:document_user_access_request -->
### Yêu cầu quyền truy cập

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-014 | Hệ thống sử dụng quyền hệ thống để tạo chứng từ chuyển đổi trong quy trình yêu cầu cấp quyền truy cập tài liệu. Việc sử dụng quyền hệ thống không làm thay đổi dữ liệu gốc của chứng từ chuyển đổi, vì hệ thống tự động tạo mới các chứng từ này. | Việc sử dụng quyền này đảm bảo hệ thống có thể tạo chứng từ khi người dùng không có quyền truy cập trực tiếp vào các loại chứng từ chuyển đổi. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/document_user_access_request.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-HC-016 | Hệ thống kiểm tra và ngăn chặn việc thay đổi trạng thái yêu cầu cấp quyền từ trạng thái đã phê duyệt nếu yêu cầu đó đã có quyền truy cập được phê duyệt hoặc đã có lệnh chuyển giao hoàn tất. Khi thực hiện hành động này, hệ thống tự động đưa các yêu cầu cấp quyền và lệnh chuyển giao liên quan về trạng thái bản thảo và xóa bỏ chúng. | Việc sử dụng quyền hệ thống đảm bảo quy trình nghiệp vụ được thực hiện đầy đủ và các dữ liệu liên quan được xử lý đúng quy trình. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/document_user_access_request.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là logic nghiệp vụ cần thiết để đảm bảo tính toàn vẹn của dữ liệu. |
| HT-HC-015 | Hệ thống sử dụng quyền quản trị để tạo yêu cầu truy cập tài liệu, nhưng việc gọi quyền quản trị (False) là hành vi chuẩn của Odoo khi tạo dữ liệu liên quan đến quyền truy cập. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/document_user_access_request.md#chuỗi-hàm-và-ghi-đè) | Giữên |
| HT-HC-017 | Trường Supporter không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/document_user_access_request.md#trường) | Giữ nguyên. |
| HT-HC-018 | Trường Transfers không xuất hiện trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/document_user_access_request.md#trường) | Giữ nguyên vì trường này phục vụ mục đích tính toán và lưu trữ dữ liệu. |
<!-- /model:document_user_access_request -->

<!-- model:document_transfer -->
### Phiếu điều chuyển

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:document_transfer -->

<!-- model:equipment_allocation -->
### Yêu cầu cấp thiết bị

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:equipment_allocation -->

<!-- model:helpdesk_ticket -->
### Phiếu hỗ trợ

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-019 | Hệ thống tự động gửi thông báo cho Trưởng nhóm khi có yêu cầu mới được tạo bởi người dùng khác không phải Trưởng nhóm. Việc gửi thông báo này được thực hiện với quyền hệ thống để đảm bảo thông báo luôn được gửi đi thành công. | Việc sử dụng quyền hệ thống ở đây là cần thiết để vượt qua các hạn chế về quyền truy cập của người dùng, đảm bảo thông báo được gửi đến Trưởng nhóm. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/helpdesk_ticket.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-HC-020 | Trường Nhãn Trạng Thái Kanban không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/helpdesk_ticket.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các view dạng Kanban hoặc các báo cáo tùy chỉnh trong tương lai. |
<!-- /model:helpdesk_ticket -->

<!-- model:knowledge_article -->
### Bài viết kiến thức

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:knowledge_article -->

<!-- model:oi_risk_management_risk -->
### oi_risk_management.risk

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-021 | Hệ thống sử dụng tham chiếu cứng đến hành động Danh sách rủi ro để hiển thị phiên bản, nhưng hành động này có thể bị thay đổi hoặc xóa bỏ trong tương lai. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/oi_risk_management_risk.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì hành động này là cần thiết để điều hướng người dùng đến danh sách phiên bản. |
| HT-HC-022 | Hệ thống sử dụng quyền hệ thống để xóa bỏ các thông tin liên quan đến người theo dõi tin nhắn của bản ghi hiện tại khi tạo bản sao của rủi ro. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/oi_risk_management_risk.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-HC-023 | Hệ thống sử dụng quyền hệ thống để lấy cấu hình loại rủi ro chính từ tham số cấu hình hệ thống. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/oi_risk_management_risk.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-HC-024 | Trường Snapshot IDs không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán số lượng Snapshot. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/oi_risk_management_risk.md#trường) | Giữ nguyên vì trường này phục vụ việc tính toán số lượng Snapshot. |
| HT-HC-025 | Trường Hoạt động không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì đây là trường dữ liệu bổ trợ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/oi_risk_management_risk.md#trường) | Giữ nguyên. |
<!-- /model:oi_risk_management_risk -->

<!-- model:document_document -->
### Tài liệu

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-026 | Hệ thống sử dụng tham chiếu cứng đến một giao diện cụ thể để hiển thị quyền truy cập của tài liệu. | Việc sử dụng tham chiếu cứng có thể gây khó khăn khi nâng cấp hoặc thay đổi cấu hình giao diện. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/document_document.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi được thiết kế để mở ra một giao diện chuyên biệt cho việc quản lý quyền truy cập. |
| HT-HC-027 | Hệ thống sử dụng tham chiếu cứng đến hành động của trình thuật sĩ để mở cửa sổ thiết lập vị trí lưu trữ vật lý cho tài liệu. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/document_document.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì hành vi này là chủ đích của hệ thống. |
| HT-HC-028 | Hệ thống sử dụng quyền hệ thống để lấy danh sách các tệp đính kèm có quyền truy cập nhằm cải thiện hiệu suất. | Việc sử dụng quyền hệ thống ở đây là cần thiết để truy cập dữ liệu của người dùng khác nhằm mục đích kiểm tra quyền truy cập. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/document_document.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-HC-029 | Hệ thống sử dụng quyền hệ thống để lấy thông tin tên, mã và thư mục làm việc của chứng từ để tạo dữ liệu mã QR. | Hệ thống lấy dữ liệu từ chứng từ khi người dùng có quyền hạn hạn chế. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/document_document.md#chuỗi-hàm-và-ghi-đè) | Giuyên. |
<!-- /model:document_document -->

<!-- model:maintenance_equipment -->
### Thiết bị bảo trì

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-030 | Trường Số lần phân bổ cuối cùng chưa được hiển thị trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/maintenance_equipment.md#trường) | Giúc nguyên vì trường này được sử dụng để phục vụ logic xử lý nút Trả lại. |
| HT-HC-031 | Trường Allocations không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/maintenance_equipment.md#trường) | Giữ nguyên vì trường này được sử dụng để tính toán số lượng và trạng thái phân bổ. |
| HT-HC-032 | Trường Lịch sử di chuyển không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/maintenance_equipment.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong báo cáo hoặc các view khác chưa được quét. |
<!-- /model:maintenance_equipment -->

<!-- model:res_company -->
### Công ty

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-033 | Hệ thống thực hiện kiểm tra và sửa lỗi chuỗi số tự động của PostgreSQL khi phát hiện chuỗi số không tồn tại trong cơ sở dữ liệu. | Việc bỏ qua phân quyền và record rule trong truy vấn SQL trực tiếp là cần thiết để hệ thống tự động sửa lỗi cấu trúc dữ liệu cơ sở dữ liệu. | Cao | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/res_company.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cấu trúc hệ thống. |
<!-- /model:res_company -->

<!-- model:sign_request -->
### Yêu cầu chữ ký

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:sign_request -->

<!-- model:action_approval_request -->
### action.approval.request

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-034 | Trường Hoạt động liên kết không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/action_approval_request.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho logic xử lý ngầm. |
| HT-HC-035 | Trường Quy tắc phê duyệt hiện diện trong hệ thống nhưng không hiển thị trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/action_approval_request.md#trường) | Giữ nguyên vì trường này không có trên view nào đã quét. |
| HT-HC-036 | Trường Mã bản ghi không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/action_approval_request.md#trường) | Giữ nguyên vì trường này chỉ dùng cho mục đích nội bộ hoặc xử lý logic hệ thống. |
<!-- /model:action_approval_request -->
