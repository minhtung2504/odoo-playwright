# Đánh giá hiện trạng: du_an_thi_cong

<!-- model:xb_cons_kpi_opening -->
### Số liệu đầu kỳ KPI

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-002 | Hệ thống cho phép Quản lý dự án chỉ đọc cấu hình dữ liệu mở đầu, nhưng vẫn cho phép thay đổi trạng thái của bản ghi đến trạng thái Xác nhận sau khi kiểm tra quyền truy cập. | Việc thay đổi trạng thái này diễn ra dưới quyền hệ thống để đảm bảo quy trình nghiệp vụ được thực hiện đúng. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/xb_cons_kpi_opening.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-DA-003 | Hệ thống sử dụng quyền hệ thống để cập nhật trạng thái đơn hàng từ xác nhận sang bản thảo. | Việc sử dụng quyền hệ thống là cần thiết để ghi đè trạng thái của các bản ghi đã xác nhận, vì hành vi chuẩn của Odoo là chặn quyền ghi trên các bản ghi đã xác nhận. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/xb_cons_kpi_opening.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi thay đổi logic chuẩn của Odoo để đáp ứng yêu cầu nghiệp vụ. |
| HT-DA-004 | Hệ thống sử dụng quyền hệ thống để truy vấn dữ liệu KPI mở đầu, đảm bảo lấy được đầy đủ dữ liệu từ các dự án thuộc công ty. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/xb_cons_kpi_opening.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cần thiết để đảm bảo tính toàn vẹn của dữ liệu khi truy vấn. |
| HT-DA-005 | Hệ thống sử dụng quyền hệ thống để truy vấn dữ liệu các mục nhập đã được xác nhận trước một thời điểm cụ thể, đảm bảo các mục nhập này không bị bỏ qua trong quá trình hiển thị trên bảng điều khiển. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/xb_cons_kpi_opening.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
<!-- /model:xb_cons_kpi_opening -->

<!-- model:project_project -->
### Dự án

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-006 | Hệ thống ngăn chặn việc lưu trữ dự án khi vẫn còn bản ghi thời gian làm việc đang trong quá trình thực hiện (WIP). | Đảm bảo tính toàn vẹn của dữ liệu thời gian làm việc. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/project_project.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-DA-007 | Hệ thống sử dụng quyền hệ thống để truy cập cấu hình của dự án nhằm lấy mẫu hiển thị tên dự án. | Việc sử dụng quyền hệ thống tại đây không làm thay đổi dữ liệu kế toán hoặc công nợ, chỉ ảnh hưởng đến cách hiển thị tên dự án. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/project_project.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn khi truy cập cấu hình hệ thống. |
<!-- /model:project_project -->

<!-- model:job_costing -->
### Dự toán chi phí - PAKD

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:job_costing -->

<!-- model:project_task -->
### Công việc

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:project_task -->

<!-- model:construction_ipc -->
### Phiếu giá IPC

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:construction_ipc -->

<!-- model:deliverable_payment_plan -->
### Kế hoạch sản lượng thanh toán

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:deliverable_payment_plan -->

<!-- model:project_progress_report -->
### Báo Cáo Sản Lượng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-008 | Trường Công ty không xuất hiện trên bất kỳ giao diện nào trong phạm vi quét. | Việc thiếu hiển thị không ảnh hưởng đến tính toán và lưu trữ dữ liệu của trường Công ty. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/project_progress_report.md#trường) | Giữ nguyên vì trường này phục vụ việc lưu trữ dữ liệu và tính toán tự động dựa trên các đơn hàng hoặc dự án liên quan. |
| HT-DA-009 | Trường Mã số hợp đồng không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu cho trường Mã số hợp đồng. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/project_progress_report.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các logic xử lý ngầm hoặc báo cáo. |
<!-- /model:project_progress_report -->

<!-- model:crossovered_budget -->
### Ngân sách

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-010 | Hệ thống sử dụng quyền hệ thống để tính toán tổng số tiền dự kiến trên các dòng ngân sách. | Việc sử dụng quyền hệ thống đảm bảo tính toán chính xác khi người dùng không có quyền truy cập vào các dòng ngân sách liên quan. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/crossovered_budget.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là xử lý logic nghiệp vụ cần thiết. |
| HT-DA-011 | Hệ thống sử dụng quyền hệ thống để tính toán và tổng hợp số liệu thực tế từ các dòng ngân sách. | Việc sử dụng quyền hệ thống đảm bảo dữ liệu được truy cập và tính toán chính xác khi người dùng có quyền hạn hạn chế. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/crossovered_budget.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi cần thiết để truy cập dữ liệu tổng hợp. |
<!-- /model:crossovered_budget -->

<!-- model:construction_change_order -->
### construction.change.order

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-012 | Trường Security Token hiện không có trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến các nghiệp vụ chính của đơn hàng thay đổi. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/construction_change_order.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích bảo mật hoặc tích hợp hệ thống. |
| HT-DA-013 | Trường Phiên bản phụ lục không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/construction_change_order.md#trường) | Giữ nguyên. |
<!-- /model:construction_change_order -->

<!-- model:project_audit_plan -->
### Kế hoạch Audit

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-014 | Hệ thống sử dụng tham chiếu cứng qua XML ID để lấy danh sách các giai đoạn của kế hoạch kiểm toán. Việc sử dụng XML ID giúp hệ thống tự động liên kết bản ghi với các giai đoạn được định nghĩa sẵn trong cấu hình. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/project_audit_plan.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cách xử lý logic nội bộ để duy trì tính toàn vẹn của dữ liệu. |
| HT-DA-015 | Hệ thống sử dụng quyền hệ thống để tìm kiếm bản ghi hiện có trong kế hoạch kiểm toán nhằm đảm bảo không bị giới hạn bởi quy tắc truy cập dữ liệu. | Việc sử dụng quyền hệ thống ở đây là cần thiết để kiểm tra sự tồn thị của bản ghi trước khi tạo mới, tránh việc bỏ sót dữ liệu do quy tắc truy cập. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/project_audit_plan.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-DA-016 | Hệ thống sử dụng quyền hệ thống để tìm kiếm bản ghi trong kế hoạch kiểm toán, loại bỏ giới hạn truy cập dữ liệu. | Việc sử dụng quyền hệ thống cho phép kiểm tra sự tồn tại của bản ghi. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/project_audit_plan.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là kỹ thực xử lý quy tắc truy cập dữ liệu. |
| HT-DA-017 | Trường Bộ phận không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/project_audit_plan.md#trường) | Giữ nguyên. |
| HT-DA-018 | Trường Bộ phận đánh giá hiện không có trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu cho trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/project_audit_plan.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong logic xử lý ngầm hoặc trên các view khác chưa được quét. |
<!-- /model:project_audit_plan -->

<!-- model:project_role -->
### project.role

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-019 | Trường Đường dẫn cấp trên không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/project_role.md#trường) | Giữ nguyên. |
| HT-DA-020 | Trường Vai trò con không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/project_role.md#trường) | Giữ nguyên. |
<!-- /model:project_role -->

<!-- model:project_work_package -->
### project.work.package

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:project_work_package -->

<!-- model:project_issue -->
### Vấn đề dự án

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:project_issue -->

<!-- model:xb_cons_kpi_cashflow -->
### Báo cáo dòng tiền thu / chi dự án

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:xb_cons_kpi_cashflow -->

<!-- model:construction_ipc_deduction -->
### Các khoản khấu trừ IPC

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-021 | Trường Tham chiếu IPC không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/construction_ipc_deduction.md#trường) | cần hỏi khách |
| HT-DA-022 | Trường Khấu trừ không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/construction_ipc_deduction.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các logic xử lý ngầm hoặc báo cáo. |
| HT-DA-023 | Trường Mô tả không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu cho trường Mô tả. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/construction_ipc_deduction.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc ẩn trên giao diện. |
| HT-DA-024 | Trường Số tiền không xuất hiện trên các giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu trực tiếp trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/construction_ipc_deduction.md#trường) | cần hỏi khách |
<!-- /model:construction_ipc_deduction -->

<!-- model:deliverable_payment_plan_line -->
### Dòng kế hoạch sản lượng thanh toán

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-025 | Trường Tên không xuất hiện trên bất kỳ giao diện nào trong phạm vi quét. | Việc thiếu hiển thị trường này không ảnh hưởng đến tính toán và lưu trữ dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/deliverable_payment_plan_line.md#trường) | cần hỏi khách |
| HT-DA-026 | Trường To Date được định nghĩa trong mô hình nhưng không xuất hiện trên bất kỳ giao diện người dùng nào. | Người dùng không thể nhìn thấy hoặc tương tác với trường To Date trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/deliverable_payment_plan_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý nội bộ hoặc tính toán. |
<!-- /model:deliverable_payment_plan_line -->

<!-- model:ipc_boq_select_wizard -->
### Cửa sổ chọn chi tiết BOQ

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:ipc_boq_select_wizard -->

<!-- model:ipc_type -->
### Loại IPC

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:ipc_type -->

<!-- model:job_type -->
### job.type

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:job_type -->

<!-- model:construction_ipc_recovery -->
### Khoản thu hồi trên IPC

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-027 | Trường Có thể xóa không xuất hiện trên giao diện người dùng. | Việc thiếu hiển thị này không ảnh hưởng đến tính năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/construction_ipc_recovery.md#trường) | Giữ nguyên vì trường này được sử dụng trong logic xử lý xóa và kiểm tra điều kiện. |
| HT-DA-028 | Trường Construction IPC không xuất hiện trên bất kỳ giao diện người dùng nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán và nghiệp vụ của hệ thống. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/construction_ipc_recovery.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các logic xử lý ngầm hoặc các giao diện chưa được quét. |
| HT-DA-029 | Trường Is Customer IPC không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/construction_ipc_recovery.md#trường) | Giữ nguyên vì trường này chỉ dùng cho logic xử lý nội bộ. |
<!-- /model:construction_ipc_recovery -->

<!-- model:construction_ipc_retention -->
### Khoản giữ lại trên IPC

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-030 | Trường Tiền tệ không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/construction_ipc_retention.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các tính toán nội bộ hoặc các view khác chưa được quét. |
| HT-DA-031 | Trường Công ty không xuất hiện trên giao diện người dùng. | Người dùng không thể thấy hoặc chọn Công ty trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/construction_ipc_retention.md#trường) | Giữ nguyên vì trường này được sử dụng để tính toán và xử lý logic nghiệp vụ nội bộ. |
<!-- /model:construction_ipc_retention -->

<!-- model:consumed_material -->
### consumed.material

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-032 | Trường Sản phẩm không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/consumed_material.md#trường) | Giữ nguyên. |
| HT-DA-033 | Trường Mô tả không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị trường này không ảnh hưởng đến dữ liệu kế toán hoặc quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/consumed_material.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các chức năng mở rộng trong tương lai. |
| HT-DA-034 | Trường Số lượng không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu cho trường Số lượng trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/consumed_material.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các tính toán nội bộ hoặc chưa được gán vào giao diện. |
| HT-DA-035 | Trường Đơn vị tính sản phẩm không xuất hiện trên bất kỳ giao diện người dùng nào. | Việc thiếu hiển thị này không ảnh hưởng đến tính toán hoặc quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/consumed_material.md#trường) | cần hỏi khách |
<!-- /model:consumed_material -->

<!-- model:job_cost_group -->
### job.cost.group

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-036 | Trường Công ty không xuất hiện trên bất kỳ giao diện nào. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/job_cost_group.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho lọc dữ liệu hoặc xử lý nội bộ. |
<!-- /model:job_cost_group -->

<!-- model:job_cost_summary -->
### job.cost.summary

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-037 | Trường Loại hiển thị không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/job_cost_summary.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các chức năng bổ sung trong tương lai. |
| HT-DA-038 | Trường Job Cost Sheet không xuất hiện trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/job_cost_summary.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc chưa được gán vào giao diện. |
| HT-DA-039 | Trường Mô tả không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/job_cost_summary.md#trường) | Giữ nguyên. |
| HT-DA-040 | Trường Tổng chi phí không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/job_cost_summary.md#trường) | cần hỏi khách |
<!-- /model:job_cost_summary -->

<!-- model:project_issue_report -->
### Thống kê vấn đề dự án

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-041 | Trường Ngày mở không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán và dữ liệu hệ thống. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/project_issue_report.md#trường) | Giữ nguyên vì trường này được định nghĩa trong báo cáo và có thể được sử dụng cho mục đích nội bộ hoặc ẩn trong giao diện. |
| HT-DA-042 | Trường Cập nhật Giai đoạn cuối cùng không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy thông tin này trên báo cáo. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/project_issue_report.md#trường) | Giữ nguyên vì trường này được định nghĩa trong SQL View để phục vụ việc tính toán hoặc lọc dữ liệu. |
<!-- /model:project_issue_report -->

<!-- model:purchase_order_advance_line -->
### purchase.order.advance.line

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-043 | Trường đơn hàng không xuất hiện trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/purchase_order_advance_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm hoặc các view cấu hình chưa được quét. |
| HT-DA-044 | Trường Tiền tệ không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/purchase_order_advance_line.md#trường) | Giữ nguyên. |
| HT-DA-045 | Trường Công ty không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/purchase_order_advance_line.md#trường) | Giữ nguyên. |
<!-- /model:purchase_order_advance_line -->

<!-- model:purchase_order_retention -->
### purchase.order.retention

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-046 | Trường Tiền tệ không xuất hiện trên giao diện người dùng. | Người dùng không thể thấy hoặc chọn Tiền tệ trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/purchase_order_retention.md#trường) | Giữ nguyên vì trường này được dùng để tính toán và lưu trữ dữ liệu cho các trường Số tiền tổng cộng, Số tiền thực tế, và Số tiền đã thanh toán. |
| HT-DA-047 | Trường Công ty không xuất hiện trên giao diện người dùng. | Việc thiếu hiển thị trường này không ảnh hưởng đến tính toán của các trường khác. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/purchase_order_retention.md#trường) | Giữ nguyên vì trường này được dùng để lưu trữ dữ liệu và tính toán. |
| HT-DA-048 | Trường Tổng tiền chưa được hiển thị trên giao diện người dùng. | Người dùng không thể thấy giá trị tổng tiền trên các màn hình hiện tại. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/purchase_order_retention.md#trường) | Giữ nguyên vì trường này được tính toán tự động dựa trên đơn hàng. |
<!-- /model:purchase_order_retention -->

<!-- model:purchase_order_wizard -->
### purchase.order.wizard

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:purchase_order_wizard -->

<!-- model:retention_mixin -->
### retention.mixin

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-049 | Trường Sản phẩm chưa được hiển thị trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu cho trường Sản phẩm. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/retention_mixin.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các view tùy chỉnh hoặc báo cáo. |
| HT-DA-050 | Trường Có thể xóa không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/retention_mixin.md#trường) | Giữ nguyên vì trường này chỉ dùng cho logic xử lý nội bộ. |
<!-- /model:retention_mixin -->

<!-- model:sale_order_advance_line -->
### sale.order.advance.line

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-051 | Trường Đơn hàng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để liên kết dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/sale_order_advance_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm. |
| HT-DA-052 | Trường Tiền tệ không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc thao tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/sale_order_advance_line.md#trường) | Giữ nguyên vì trường này không có trên giao diện nhưng vẫn cần thiết cho logic xử lý nội bộ. |
| HT-DA-053 | Trường Công ty không xuất hiện trên bất kỳ giao diện nào. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/sale_order_advance_line.md#trường) | cần hỏi khách |
<!-- /model:sale_order_advance_line -->

<!-- model:sale_order_retention -->
### sale.order.retention

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-054 | Trường Tiền tệ không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để phục vụ tính toán và lưu trữ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/sale_order_retention.md#trường) | Giữ nguyên vì trường này được thiết lập để tự động cập nhật từ đơn hàng và phục vụ tính toán các trường số tiền. |
| HT-DA-055 | Trường Công ty không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán của các trường Tổng tiền, Thực tế, và Đã thanh toán. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/sale_order_retention.md#trường) | Giữ nguyên vì trường Công ty được thiết lập để lấy giá trị từ đơn hàng và lưu trữ dữ liệu. |
<!-- /model:sale_order_retention -->

<!-- model:contract_detail -->
### contract.detail

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-056 | Trường Đơn hàng bán hàng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/contract_detail.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các view cấu hình hoặc báo cáo. |
| HT-DA-057 | Trường Đơn hàng mua không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc thao tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/contract_detail.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm hoặc tính toán. |
| HT-DA-058 | Trường Sequence không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/contract_detail.md#trường) | cần hỏi khách |
| HT-DA-059 | Trường Mô tả không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu cho trường Mô tả. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/contract_detail.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc chưa được triển khai trên giao diện. |
<!-- /model:contract_detail -->

<!-- model:executed_value_after_vat -->
### Giá trị thực hiện (Sau VAT)

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-060 | Trường Phân loại không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/executed_value_after_vat.md#trường) | Giữ nguyên. |
| HT-DA-061 | Trường IPC không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/executed_value_after_vat.md#trường) | Giữ nguyên. |
| HT-DA-062 | Trường Giá trị thực hiện trước đó không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/executed_value_after_vat.md#trường) | Giữ nguyên. |
| HT-DA-063 | Trường Giá trị thực hiện hiện tại không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/executed_value_after_vat.md#trường) | Giữ nguyên. |
<!-- /model:executed_value_after_vat -->

<!-- model:executed_value_before_vat -->
### Giá trị thực hiện (Trước VAT)

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-064 | Trường Phân loại không xuất hiện trên bất kỳ giao diện nào. | Người dùng không thể nhìn thấy hoặc nhập liệu cho trường Phân loại. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/executed_value_before_vat.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc chưa được triển khai trên giao diện. |
| HT-DA-065 | Trường IPC không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/executed_value_before_vat.md#trường) | Giữ nguyên. |
| HT-DA-066 | Trường Giá trị thực hiện trước đó không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/executed_value_before_vat.md#trường) | Giữ nguyên. |
| HT-DA-067 | Trường Giá trị thực hiện hiện tại không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/executed_value_before_vat.md#trường) | Giữ nguyên. |
<!-- /model:executed_value_before_vat -->

<!-- model:ipc_invoice_line_wizard -->
### Nhóm dòng hóa đơn cho IPC

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-068 | Trường Wizard ID không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/ipc_invoice_line_wizard.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong logic xử lý ngầm. |
| HT-DA-069 | Trường IPC Lines to Group không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/ipc_invoice_line_wizard.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho nội bộ hoặc xử lý logic ngầm. |
| HT-DA-070 | Trường Mô tả tùy chỉnh không xuất hiện trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/ipc_invoice_line_wizard.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các mục đích nội bộ hoặc ẩn trên giao diện. |
| HT-DA-071 | Trường Tổng tiền chưa được hiển thị trên giao diện người dùng. | Người dùng không thấy được giá trị tổng tiền trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/ipc_invoice_line_wizard.md#trường) | cần hỏi khách |
<!-- /model:ipc_invoice_line_wizard -->
