# Đánh giá hiện trạng: ke_toan_tai_chinh

<!-- model:account_business_offset -->
### Bù trừ công nợ

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-001 | Hệ thống sử dụng quyền hệ thống để lấy thông tin đối tác từ nhân viên khi loại đối ứng là thanh toán trước cho nhà cung cấp. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_business_offset.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là kỹ thuật để đảm bảo tính toàn vẹn của dữ liệu. |
<!-- /model:account_business_offset -->

<!-- model:vendor_inbound_bill -->
### Hóa đơn đầu vào

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-002 | Hệ thống sử dụng quyền hệ thống để cập nhật trạng thái đơn hàng sau khi nhập dữ liệu từ OCR, nhằm đảm bảo quy trình phê duyệt và khớp lệnh trước khi tạo hóa đơn. | Việc sử dụng quyền hệ thống ở đây là cần thiết để cập qua các bước kiểm tra của Odoo chuẩn nhằm đảm bảo tính toàn vẹn của dữ liệu. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/vendor_inbound_bill.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là xử lý logic nghiệp vụ cần thiết. |
| HT-KT-003 | Hệ thống kiểm tra trạng thái phê duyệt của hóa đơn OCR trước khi tạo hóa đơn nhà cung cấp. Hệ thống yêu cầu hóa đơn phải ở trạng thái phê duyệt hoặc xác nhận trước khi thực hiện hành động tạo hóa đơn. | Đảm bảo quy trình phê duyệt hóa đơn OCR trước khi ghi nhận hóa trình toán. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/vendor_inbound_bill.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là kiểm tra logic nghiệp vụ quan trọng. |
<!-- /model:vendor_inbound_bill -->

<!-- model:stock_history_avg_cost -->
### stock.history.avg.cost

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-004 | Trường Trạng thái hoạt động không xuất hiện trên bất kỳ giao diện người dùng nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán hoặc dữ liệu kế toán. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/stock_history_avg_cost.md#trường) | Giữ nguyên vì trường này không cần hiển thị trên giao diện. |
| HT-KT-005 | Trường Tiền tệ không xuất hiện trên bất kỳ giao diện người dùng nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/stock_history_avg_cost.md#trường) | Giữ nguyên. |
<!-- /model:stock_history_avg_cost -->

<!-- model:account_asset_asset -->
### Tài sản

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-006 | Hệ thống sử dụng quyền hệ thống để lấy giá trị phân bổ phân tích cho tài sản cố định khi thực hiện sao chép dữ liệu. | Việc sử dụng quyền hệ thống đảm bảo dữ liệu phân bổ phân tích được sao chép chính xác từ bản ghi gốc. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_asset_asset.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là xử lý logic nghiệp vụ cần thiết. |
<!-- /model:account_asset_asset -->

<!-- model:account_asset_depreciation_line -->
### Chi tiết Khấu hao Tài sản

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-007 | Hệ thống cho phép nhiều module cùng ghi đè hàm xử lý chuẩn bị dữ liệu cho bút toán, nhưng chỉ bản ghi đè cuối cùng và các tầng gọi hàm chuẩn từ bản ghi đè đó mới có hiệu ý lực. | Việc chồng chéo nhiều lớp ghi đè có thể gây khó khăn cho việc kiểm soát quy trình và nâng cấp hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_asset_depreciation_line.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-KT-008 | Hệ thống sử dụng quyền hệ thống để lấy thông tin phân bổ phân tích từ tài sản cố định. Việc này cần thiết vì thông tin phân bổ phân tích có thể bị hạn chế quyền truy cập bởi người dùng thông thường. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_asset_depreciation_line.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-KT-009 | Trường Công ty không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để lưu trữ dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_asset_depreciation_line.md#trường) | Giữ nguyên. |
| HT-KT-010 | Trường Số lượng tháng trong một kỳ không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán và lưu trữ dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_asset_depreciation_line.md#trường) | Giữ nguyên vì trường này được sử dụng để tính toán ngày bắt đầu và ngày kết thúc của dòng khấu hao. |
| HT-KT-011 | Trường Loại không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_asset_depreciation_line.md#trường) | Giữ nguyên. |
<!-- /model:account_asset_depreciation_line -->

<!-- model:loan_borrowing_order -->
### Hợp đồng Vay

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-012 | Trường Hoàn tiền gốc không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán hoặc dữ liệu kế toán. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrowing_order.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các view cấu hình hoặc báo cáo chưa được quét. |
<!-- /model:loan_borrowing_order -->

<!-- model:loan_borrow_disbursement -->
### Kế hoạch Giải ngân

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-013 | Trường Đối tác không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_disbursement.md#trường) | Giữ nguyên. |
| HT-KT-014 | Trường Tài khoản được định nghĩa nhưng chưa xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để phục vụ tính toán hoặc liên kết dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_disbursement.md#trường) | Giữ nguyên vì trường này được thiết lập để lấy giá trị từ Hợp đồng và phục vụ việc tính toán các dòng thanh toán. |
| HT-KT-015 | Trường Thanh toán không xuất hiện trên giao diện người dùng. | Người dùng không thể thấy hoặc tương tác với trường Thanh toán trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_disbursement.md#trường) | Giữ nguyên vì trường này được tính toán tự động và có thể được sử dụng cho các logic xử lý ngầm. |
<!-- /model:loan_borrow_disbursement -->

<!-- model:loan_borrow_refund_line -->
### Chi tiết hoàn gốc khoản vay

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-016 | Trường Thanh toán không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_refund_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc trong các wizard. |
| HT-KT-017 | Trường Chứng từ kế toán không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_refund_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý nội bộ hoặc các view chưa được quét. |
| HT-KT-018 | Trường Đối tác không xuất hiện trên bất kỳ giao diện người dùng nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_refund_line.md#trường) | Giữ nguyên. |
| HT-KT-019 | Trường Công ty không xuất hiện trên các giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này được thiết lập để lấy giá trị từ đơn hàng. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_refund_line.md#trường) | Giữ nguyên. |
<!-- /model:loan_borrow_refund_line -->

<!-- model:loan_borrow_interest_line -->
### Chi tiết lãi suất khoản vay

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-020 | Trường Đối tác không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_interest_line.md#trường) | Giữ nguyên. |
| HT-KT-021 | Trường Hóa đơn không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_interest_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho logic xử lý nội bộ hoặc chưa được gán vào giao diện. |
| HT-KT-022 | Trường Billed Amount và Fully Billed hiện diện trong mô hình nhưng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì các trường này có thể được sử dụng cho mục đích kỹ thuật hoặc tính toán nội bộ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_interest_line.md#trường) | cần hỏi khách |
<!-- /model:loan_borrow_interest_line -->

<!-- model:loan_lending_order -->
### Hợp đồng Cho Vay

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-023 | Trường Số lượng hoàn tiền không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lending_order.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc tính toán nội bộ. |
| HT-KT-024 | Trường Lãi suất/Số dòng lãi không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này không được sử dụng trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lending_order.md#trường) | Giữ nguyên vì trường này không ảnh hưởng đến quy trình nghiệp vụ. |
| HT-KT-025 | Trường Hóa đơn không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lending_order.md#trường) | Giữ nguyên. |
<!-- /model:loan_lending_order -->

<!-- model:loan_lend_disbursement -->
### Kế hoạch Giải ngân

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-026 | Trường Đối tác không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lend_disbursement.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các báo cáo hoặc logic xử lý ngầm. |
| HT-KT-027 | Trường Tài khoản được định nghĩa nhưng không xuất hiện trên các giao diện người dùng. | Việc thiếu hiển thị không ảnh hưởng đến tính toán và lưu trữ dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lend_disbursement.md#trường) | Giữ nguyên vì trường này có thể dùng cho mục đích nội bộ hoặc logic xử lý ngầm. |
| HT-KT-028 | Trường Thanh toán không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị trường này không ảnh hưởng đến tính toán và lưu trữ dữ liệu vì trường được thiết lập để lưu trữ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lend_disbursement.md#trường) | Giữ nguyên vì trường này phục vụ mục đích tính toán và lưu trữ nội bộ. |
<!-- /model:loan_lend_disbursement -->

<!-- model:loan_lend_refund_line -->
### Chi tiết dòng hoàn gốc cho vay

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-029 | Trường Thanh toán không xuất hiện trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lend_refund_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm. |
| HT-KT-030 | Trường Chứng từ kế toán không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lend_refund_line.md#trường) | Giữ nguyên. |
| HT-KT-031 | Trường Đối tác không xuất hiện trên bất kỳ giao diện người dùng nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lend_refund_line.md#trường) | Giữ nguyên. |
| HT-KT-032 | Trường Công ty không xuất hiện trên các giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lend_refund_line.md#trường) | Giữ nguyên. |
<!-- /model:loan_lend_refund_line -->

<!-- model:loan_lend_interest_line -->
### Chi tiết dòng lãi cho vay

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-033 | ... | ... | Thấp | ... | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lend_interest_line.md#trường) | ... |
| HT-KT-034 | Trường Hóa đơn không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lend_interest_line.md#trường) | Giữ nguyên. |
| HT-KT-035 | Trường Số tiền đã lập hóa đơn hiện chưa có trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu cho trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lend_interest_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các mục đích kỹ thuật hoặc tính toán nội bộ. |
<!-- /model:loan_lend_interest_line -->

<!-- model:vendor_bill_ocr_request -->
### Yêu cầu OCR hóa đơn nhà cung cấp

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-036 | Hệ thống trích xuất thời gian chờ từ tiêu đề Retry-After trong phản hồi lỗi của OpenAI nếu có. Nếu quá trình chuyển đổi giá trị sang số nguyên bị lỗi, hệ thống bỏ qua và trả về giá trị rỗng. | Việc bỏ qua lỗi chuyển đổi giá trị không làm ảnh hưởng đến quy trình nghiệp vụ chính. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/vendor_bill_ocr_request.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là xử lý ngoại lệ cho phản hợp hồi từ bên thứ ba. |
| HT-KT-037 | Hệ thống kiểm tra sự hiện diện của khóa API cho tích hợp ChatGPT trước khi cho phép sử dụng tính năng AI. | Việc kiểm tra này đảm bảo người dùng không gặp lỗi hệ thống khi chưa cấu hình. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/vendor_bill_ocr_request.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-KT-038 | Hệ thống sử dụng quyền hệ thống để tìm kiếm hóa đơn đầu vào từ nhà cung cấp được đồng bộ hóa, nhằm đảm bảo việc truy xuất dữ liệu đầy đủ từ các hóa đơn đã được đồng bộ. | Việc sử dụng quyền hệ thống tại đây là cần thiết để truy cập dữ liệu hóa đơn đầu vào, tránh việc bị hạn chế bởi quy trình phân quyền của các hóa đơn cũ. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/vendor_bill_ocr_request.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-KT-039 | Hệ thống sử dụng quyền hệ thống để truy cập cấu hình tích hợp ChatGPT và lấy thông tin mô hình ngôn ngữ. | Việc sử dụng quyền hệ thống là cần thiết để đảm bảo hệ thống có thể đọc được các thông số cấu hình chung của ứng dụng. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/vendor_bill_ocr_request.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
<!-- /model:vendor_bill_ocr_request -->

<!-- model:hr_expense -->
### Chi phí

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_expense -->

<!-- model:hr_expense_sheet -->
### Báo cáo chi phí

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:hr_expense_sheet -->

<!-- model:account_journal -->
### Sổ nhật ký

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:account_journal -->

<!-- model:account_analytic_account -->
### Mã công trình vụ việc

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-040 | Trường Dòng ngân sách giao thoa không xuất hiện trên bất kỳ giao diện nào trong phạm vi quét. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ phục vụ việc tính toán và tìm kiếm. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_analytic_account.md#trường) | Giữ nguyên vì trường này được sử dụng để tính toán và tìm kiếm dữ liệu ngân sách. |
| HT-KT-041 | Trường Giới hạn mức độ nhân viên chuyển đổi phát hiện chưa được hiển thị trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_analytic_account.md#trường) | cần hỏi khách |
<!-- /model:account_analytic_account -->

<!-- model:account_analytic_distribution_model -->
### Mô hình phân bổ phân tích

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-042 | Hệ thống tự động tìm kiếm mô hình phân bổ chi phí dựa trên các trường dữ liệu được cung cấp. Khi gặp lỗi trong quá trình tính toán điểm số khớp nối, hệ thống bỏ qua và tiếp tục xử lý các bản ghi khác. | Việc bỏ qua lỗi giúp hệ thống không bị dừng đột ngột khi dữ liệu đầu vào không khớp với quy tắc phân bổ, nhưng có thể khiến người dùng không nhận diện được lỗi dữ liệu. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_analytic_distribution_model.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cơ chế xử lý ngoại lệ để đảm bảo tính liên tục của quy trình nghiệp vụ. |
| HT-KT-043 | Hệ thống sử dụng quyền hệ thống để lấy cấu hình từ tham số hệ thống nhằm xác định xem có thực hiện tính toán phân bổ phân tích theo phòng ban hay không. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_analytic_distribution_model.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-KT-044 | Hệ thống sử dụng quyền hệ thống để lấy cấu hình từ tham số cấu hình hệ thống cho trường Thành phần kế hoạch phân tích. | Việc sử dụng quyền hệ thống ở đây là cần thiết để đảm bảo quyền truy cập vào tham số cấu hình hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_analytic_distribution_model.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn cho việc truy cập tham số cấu hình hệ thống. |
<!-- /model:account_analytic_distribution_model -->

<!-- model:account_analytic_plan -->
### Chiều phân tích

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-045 | Hệ thống sử dụng quyền hệ thống để lấy thông tin cấu hình công ty từ tham số cấu hình. | Việc sử dụng quyền hệ thống ở đây là cần thiết để truy cập dữ liệu cấu hình chung. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_analytic_plan.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-KT-046 | Hệ thống tự động tạo mới hoặc xóa bỏ các trường dữ liệu trên các mô hình liên quan khi thực hiện đồng bộ hóa tên cột cho kế hoạch phân tích. | Việc sử dụng quyền hệ thống đảm bảo các thay đổi cấu trúc dữ liệu được thực hiện chính xác trên các mô hình liên quan. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_analytic_plan.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi thay đổi cấu trúc dữ liệu bắt buộc. |
<!-- /model:account_analytic_plan -->

<!-- model:payment_provider -->
### Nhà cung cấp dịch vụ Thanh toán

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:payment_provider -->

<!-- model:purchase_requisition -->
### Hợp đồng mua hàng

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:purchase_requisition -->

<!-- model:wizard_l10n_vn_c200_s10dn -->
### wizard.l10n_vn.c200_s10dn

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:wizard_l10n_vn_c200_s10dn -->

<!-- model:wizard_l10n_vn_c200_s11dn -->
### wizard.l10n_vn.c200_s11dn

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:wizard_l10n_vn_c200_s11dn -->

<!-- model:wizard_l10n_vn_c200_s12dn -->
### wizard.l10n_vn.c200_s12dn

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-047 | Trường Mô tả sản phẩm không xuất hiện trên giao diện người dùng. | Người dùng không thấy thông tin mô tả sản phẩm trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/wizard_l10n_vn_c200_s12dn.md#trường) | Giữ nguyên vì trường này được sử dụng để in báo cáo. |
| HT-KT-048 | Trường Đơn vị tính không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/wizard_l10n_vn_c200_s12dn.md#trường) | Giữ nguyên vì trường này được sử dụng để lấy dữ liệu cho báo cáo. |
| HT-KT-049 | Trường Mã nội bộ không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường Mã nội bộ trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/wizard_l10n_vn_c200_s12dn.md#trường) | Giữ nguyên vì trường này chỉ được sử dụng để lấy dữ liệu cho báo cáo. |
<!-- /model:wizard_l10n_vn_c200_s12dn -->

<!-- model:wizard_l10n_vn_stock_inout -->
### wizard.l10n_vn.stock_inout

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:wizard_l10n_vn_stock_inout -->

<!-- model:account_account_tag -->
### Thẻ Tài khoản

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-050 | Trường Mã không xuất hiện trên bất kỳ giao diện nào trong phạm vi quét. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_account_tag.md#trường) | Giữ nguyên. |
<!-- /model:account_account_tag -->

<!-- model:account_fiscal_position -->
### Vị trí tài chính

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:account_fiscal_position -->

<!-- model:account_tax_group -->
### Nhóm thuế

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:account_tax_group -->

<!-- model:account_fiscal_position_account -->
### Tài khoản khớp trong vị thế tài chính

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-051 | Trường Loại tài khoản nguồn không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_fiscal_position_account.md#trường) | Giữ nguyên vì trường này được tính toán tự động và chỉ dùng để kiểm tra tính hợp lệ của dữ liệu. |
<!-- /model:account_fiscal_position_account -->

<!-- model:account_move_send -->
### Account Move Send

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-052 | Hệ thống thay đổi logic gửi hóa đơn điện tử tại Việt Nam bằng cách bỏ qua hàm chuẩn của Odoo khi xử lý file đính kèm. Việc này được thực hiện để đảm bảo các tệp tin hóa đơn điện tử được gán đúng vị trí và cập nhật trạng thái gửi hóa đơn. | Thay đổi hành vi chuẩn của Odoo để đáp ứng yêu cầu nghiệp vụ đặc thù của Việt Nam. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_move_send.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là thay đổi logic nghiệp vụ bắt buộc. |
<!-- /model:account_move_send -->

<!-- model:account_reconcile_model -->
### Thiết lập sẵn để tạo bút toán trong quá trình khớp hóa đơn và thanh toán

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:account_reconcile_model -->

<!-- model:account_reconcile_model_line -->
### Các quy tắc đối chiếu dữ liệu

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:account_reconcile_model_line -->

<!-- model:account_report_expression -->
### Chi tiết báo cáo kế toán

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-053 | Hệ thống có chứa các dòng chú thích mã nguồn với nội dung TODO hoặc FIXME và lệnh in dữ liệu. | Việc tồn tại các dòng chú thích này không ảnh hưởng đến tính năng nghiệp vụ của báo cáo. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_report_expression.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là ghi chú của lập trình viên. |
<!-- /model:account_report_expression -->

<!-- model:account_report_line -->
### Chi tiết báo cáo kế toán

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-054 | ... | ... | Cao | ... | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_report_line.md#chuỗi-hàm-và-ghi-đè) | ... |
| HT-KT-055 | Hệ thống có chứa các dòng chú thích lập trình và lệnh in dữ liệu trong mã nguồn. | Không ảnh hưởng đến nghiệp vụ và dữ liệu kế toán. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_report_line.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là ghi chú của lập trình viên. |
<!-- /model:account_report_line -->

<!-- model:account_tax_repartition_line -->
### Chi tiết phân bổ thuế

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:account_tax_repartition_line -->

<!-- model:account_analytic_applicability -->
### Phạm vi áp dụng của Kế hoạch Phân tích

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:account_analytic_applicability -->

<!-- model:account_edi_document -->
### Tài liệu điện tử cho account.move

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:account_edi_document -->

<!-- model:account_edi_format -->
### Định dạng EDI

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-056 | Hệ thống kiểm tra điều kiện phát hành hóa đơn điện tử dựa trên cấu hình và trạng thái hóa đơn. Các quy tắc bao gồm: hóa đơn khách hàng mới được phép phát hành; hóa đơn phải ở trạng thái Đã ghi sổ; hóa đơn không được phát lừa đổi loại tiền tệ giữa hóa đơn gốc và hóa đơn điều chỉnh; địa chỉ và mã số thuế của khách hàng, công ty và ngày hóa đơn phải hợp lệ; ngày hóa đơn phải trùng với ngày hiện tại; ngày hóa đơn phải lớn hơn hoặc bằng ngày bắt đầu phát hành hóa đơn điện tử của công ty. | Hệ thống đảm bảo tính hợp lệ của dữ liệu hóa đơn điện tử trước khi phát hành. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_edi_format.md#chuỗi-hàm-và-ghi-đè) | giữ nguyên |
<!-- /model:account_edi_format -->

<!-- model:account_update_tax_tags_wizard -->
### Công cụ cập nhật thẻ thuế

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:account_update_tax_tags_wizard -->

<!-- model:account_payment -->
### Thanh toán

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:account_payment -->

<!-- model:abstract_loan_order -->
### Hợp đồng Vay Trừu tượng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-057 | Hệ thống thực hiện việc mở cửa sổ xem chi tiết các bút toán kế toán khi người dùng chọn hành động xem bút toán. Hệ thống kiểm tra số lượng bút toán trong danh sách lấy được, nếu có nhiều hơn một bút toán thì hiển thị danh sách, nếu chỉ có một bút tác thì hiển thị cửa sổ chi tiết. | Việc thiết lập hành vi này giúp người dùng không phải thao tác nhiều việc để xem chi tiết từng bút toán. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_loan_order.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì hành vi này là sự cải thiện cho người dùng. |
<!-- /model:abstract_loan_order -->

<!-- model:account_auto_transfer_model -->
### Mô hình tự động kết chuyển tài khoản

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-058 | Trường Tài khoản nguồn không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_auto_transfer_model.md#trường) | Giữ nguyên. |
| HT-KT-059 | Trường Tài khoản đích không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_auto_transfer_model.md#trường) | Giữ nguyên. |
| HT-KT-060 | Trường Chứng từ chuyển đổi không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_auto_transfer_model.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm. |
<!-- /model:account_auto_transfer_model -->

<!-- model:account_payment_allocation_line -->
### Phân bổ thanh toán

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-061 | Hệ thống có 4 lớp ghi đè chức năng kiểm tra trạng thái thanh toán, nhưng chỉ bản ghi đè cuối cùng và các tầng nó gọi hàm chuẩn của Odoo mới có hiệu lực. | Việc chồng chéo nhiều lớp ghi đè có thể gây khó khăn cho việc bảo trì và nâng cấp hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_payment_allocation_line.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì cấu trúc này đảm bảo tính đúng đắn của logic nghiệp vụ tại thời điểm hiện tại. |
<!-- /model:account_payment_allocation_line -->

<!-- model:account_move_merge_wizard -->
### Trình gộp hóa đơn

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:account_move_merge_wizard -->

<!-- model:employee_advance -->
### Tạm ứng nhân viên

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:employee_advance -->

<!-- model:account_spread -->
### Phân bổ tài khoản

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-062 | Trường Loại phân bổ không xuất hiện trên bất kỳ giao diện người dùng nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_spread.md#trường) | Giữ nguyên. |
| HT-KT-063 | Trường Dòng hóa đơn không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_spread.md#trường) | Giữ nguyên. |
<!-- /model:account_spread -->

<!-- model:account_move -->
### Bút toán

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:account_move -->

<!-- model:account_bank_statement_line -->
### Dòng sao kê ngân hàng

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:account_bank_statement_line -->

<!-- model:account_bank_statement -->
### Sao kê ngân hàng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-064 | Trường Bank Connector Account và Bank Connector Checkpoint Date hiện diện trong hệ thống nhưng không được hiển thị trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với các trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_bank_statement.md#trường) | cần hỏi khách |
| HT-KT-065 | Trường Ngày kiểm tra của kết nối ngân hàng không xuất hiện trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_bank_statement.md#trường) | Giữ nguyên vì trường này được định nghĩa để phục vụ mục đích kỹ thuật hoặc báo cáo. |
| HT-KT-066 | Trường Kết nối ngân hàng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để lưu trữ dữ liệu liên quan đến kết nối ngân hàng. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_bank_statement.md#trường) | Giữ nguyên vì trường này được thiết lập để lưu trữ dữ liệu liên quan đến kết nối ngân hàng. |
| HT-KT-067 | Trường Nhà cung cấp kết nối ngân hàng không xuất hiện trên bất kỳ giao diện người dùng nào. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để lưu trữ dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_bank_statement.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm. |
<!-- /model:account_bank_statement -->

<!-- model:account_chart_template -->
### Mẫu Tài khoản

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-068 | Hệ thống cho phép nhiều module cùng ghi đè hàm xử lý việc tải dữ liệu, nhưng chỉ bản ghi đè cuối cùng và các tầng gọi hàm gốc từ bản ghi đè đó mới có hiệu trình lực. | Việc ghi đè chồng chéo có thể gây khó khăn cho việc bảo trì và nâng cấp hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_chart_template.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cấu trúc kỹ thuật của O tạo đơn hàng. |
<!-- /model:account_chart_template -->

<!-- model:account_move_line -->
### Hạng mục bút toán

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:account_move_line -->

<!-- model:account_report -->
### Báo cáo kế toán

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:account_report -->

<!-- model:account_report_column -->
### Cột báo cáo kế toán

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-069 | Trường Chế độ in không xuất hiện trên giao diện người dùng nhưng được sử dụng để lọc dữ liệu trong báo cáo. | Không ảnh hưởng đến tính đúng đắn của dữ liệu kế toán. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_report_column.md#trường) | Giữ nguyên vì đây là trường dữ liệu bổ trợ cho logic xử lý báo cáo. |
| HT-KT-070 | Trường Kế hoạch phân tích tài chính không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_report_column.md#trường) | Giữ nguyên vì trường này chỉ phục vụ cho logic xử lý nội bộ. |
<!-- /model:account_report_column -->

<!-- model:account_tax -->
### Thuế

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-071 | Trường Miễn thuế không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_tax.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý nội bộ. |
| HT-KT-072 | Trường Không thể tính thuế không xuất hiện trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_tax.md#trường) | Giữ nguyên vì trường này chỉ dùng cho mục đích nội bộ hoặc tính toán ngầm. |
<!-- /model:account_tax -->

<!-- model:re_loan_note -->
### re.loan.note

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-073 | Hệ thống sử dụng quyền hệ thống để tìm kiếm hoặc khởi tạo chuỗi số tự động cho ghi chú khoản vay theo từng công ty. | Việc sử dụng quyền hệ thống ở đây là cần thiết để truy cập dữ liệu cấu hình hệ thống và đảm bảo việc tạo mới chuỗi số tự động khi chưa có cấu hình cho từng công ty. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/re_loan_note.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-KT-074 | Trường Dòng thu thập đã được định nghĩa nhưng chưa xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến tính năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/re_loan_note.md#trường) | Giữ nguyên vì trường này phục vụ cho việc tính toán tự động. |
<!-- /model:re_loan_note -->

<!-- model:ipc_tag -->
### Gắn thẻ IPC

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:ipc_tag -->

<!-- model:purchase_requisition_create_alternative -->
### Công cụ dùng để đặt trước giá trị cho đơn mua hàng dự trù

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:purchase_requisition_create_alternative -->

<!-- model:purchase_requisition_type -->
### Loại yêu cầu mua hàng

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:purchase_requisition_type -->

<!-- model:purchase_order_requisition_union -->
### purchase.order.requisition.union

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-075 | Trường Mã tham chiếu không xuất hiện trên bất kỳ giao diện người dùng nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/purchase_order_requisition_union.md#trường) | Giữ nguyên. |
| HT-KT-076 | Trường Đối tác không xuất hiện trên bất kỳ giao diện nào đã quét. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để hiển thị thông tin. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/purchase_order_requisition_union.md#trường) | Giữ nguyên. |
<!-- /model:purchase_order_requisition_union -->

<!-- model:purchase_requisition_payment_wizard -->
### purchase.requisition.payment.wizard

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-077 | Hệ thống sử dụng quyền hệ thống để tạo chứng từ thanh toán khi thực hiện thanh toán trước cho yêu cầu mua hàng. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/purchase_requisition_payment_wizard.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi thay đổi logic chuẩn để đảm bảo quy trình nghiệp vụ. |
<!-- /model:purchase_requisition_payment_wizard -->

<!-- model:asset_asset_report -->
### Phân tích tài sản

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-078 | Trường Giá trị khấu hao không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không gây ảnh hưởng đến tính toán hoặc dữ liệu kế toán. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/asset_asset_report.md#trường) | Giữ nguyên vì trường này phục vụ việc truy vấn dữ liệu cho báo cáo. |
<!-- /model:asset_asset_report -->

<!-- model:account_group -->
### Nhóm tài khoản

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-079 | Trường Loại tài khoản không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_group.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho nội bộ hoặc cho các chức năng khác không cần hiển thị. |
<!-- /model:account_group -->

<!-- model:approval_support_change_data_wizard -->
### approval.support.change.data.wizard

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:approval_support_change_data_wizard -->

<!-- model:asset_fill_missing_values_wizard -->
### Điền giá trị còn thiếu đến tài sản

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-080 | Hệ thống sử dụng quyền hệ thống để lấy giá trị phân bổ phân tích cho ứng viên phát hiện hiện trạng khi người dùng có quyền phân tích kế toán. | Việc sử dụng quyền hệ thống đảm bảo dữ liệu được lấy đúng từ tài sản cố định khi quyền truy cập của người dùng bị hạn chế. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/asset_fill_missing_values_wizard.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi được thiết kế để xử lý quyền truy cập dữ liệu. |
| HT-KT-081 | Hệ thống sử dụng quyền hệ thống để truy cập trường Phân bổ phân tích khi thực hiện chuẩn bị giá trị cho tài sản cố định. | Hường dữ liệu từ các bản ghi có hạn chế truy cập. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/asset_fill_missing_values_wizard.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-KT-082 | Hệ thống sử dụng quyền hệ thống để thực hiện việc cập nhật giá trị cho tài sản cố định khi quyền ghi của người dùng hiện tại không đủ. | Việc sử dụng quyền hệ thống là cần thiết để đảm bảo dữ liệu được cập nhật thành công trong trường hợp người dùng không có quyền ghi trực tiếp. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/asset_fill_missing_values_wizard.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là xử lý logic nghiệp vụ cần thiết. |
<!-- /model:asset_fill_missing_values_wizard -->

<!-- model:sign_template -->
### Mẫu ký

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-083 | Hệ thống kiểm tra sự tồn tại của mẫu hướng dẫn sử dụng cho việc ký duyệt mẫu, nếu không tìm thấy mẫu này thì hiển thị thông báo yêu cầu tải lên tệp PDF. | Thay đổi hành vi chuẩn của Odoo gây khó nâng cấp. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_template.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là xử lý ngoại lệ cho trường hợp không có dữ liệu mẫu. |
| HT-KT-084 | Trường Số trang không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_template.md#trường) | Giữ nguyên vì đây là trường tính toán và lưu trữ dữ liệu nội bộ. |
| HT-KT-085 | Trường Yêu cầu ký kết không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị cho người dùng. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_template.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý nội bộ hoặc tính toán. |
| HT-KT-086 | Trường Có yêu cầu ký không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy trạng thái này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_template.md#trường) | Giữ nguyên vì trường này được tính toán tự động và phục vụ cho các logic xử lý hệ thống. |
<!-- /model:sign_template -->

<!-- model:workflow_allocate_payment_wizard_line -->
### Dòng hướng dẫn phân bổ thanh toán

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-087 | Trường Phân bổ thanh toán không xuất hiện trên bất kỳ giao diện người dùng nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/workflow_allocate_payment_wizard_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các bước xử lý nội bộ hoặc xử lý dữ liệu ngầm. |
<!-- /model:workflow_allocate_payment_wizard_line -->

<!-- model:xb_bank_statement_import_batch -->
### xb.bank.statement.import.batch

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-088 | Trường Tên sổ sách không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_statement_import_batch.md#trường) | Giữ nguyên. |
| HT-KT-089 | Trường Kết nối cổng thanh toán không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_statement_import_batch.md#trường) | Giữ nguyên. |
| HT-KT-090 | Trường Kênh nguồn không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_statement_import_batch.md#trường) | Giữ nguyên. |
<!-- /model:xb_bank_statement_import_batch -->

<!-- model:abstract_disbursement_payment_match -->
### Tóm tắt khoản thanh toán giải ngân

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-091 | Trường Thanh toán không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường Thanh toán trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_disbursement_payment_match.md#trường) | Giữ nguyên vì trường này được sử dụng để tính toán và ràng buộc dữ liệu. |
| HT-KT-092 | Trường Tên không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_disbursement_payment_match.md#trường) | Giữ nguyên. |
| HT-KT-093 | Trường Ngày thanh toán không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc thao tác với trường Ngày thanh toán trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_disbursement_payment_match.md#trường) | Giữ nguyên vì trường này được dùng để phục vụ các ràng buộc kiểm tra dữ liệu. |
| HT-KT-094 | Trường Tiền tệ không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc thao tác trực tiếp trên trường này. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_disbursement_payment_match.md#trường) | cần hỏi khách |
<!-- /model:abstract_disbursement_payment_match -->

<!-- model:abstract_interest_invoicing_wizard -->
### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-095 | Hệ thống kiểm tra trạng thái dòng lãi suất trước khi tạo hóa đơn, yêu cầu trạng thái Xác nhận và kiểm tra xem dòng lãi suất đã được hóa đơn đầy đủ chưa. | Việc kiểm tra này đảm bảo dữ liệu hóa đơn được tạo ra từ các dòng lãi suất hợp lệ và chưa được thanh toán. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_interest_invoicing_wizard.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là kiểm tra nghiệp vụ quan trọng. |
<!-- /model:abstract_interest_invoicing_wizard -->

<!-- model:abstract_loan_disbursement -->
### Kế hoạch Giải ngân

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-096 | Hệ thống đang sử dụng tham chiếu cứng đến giao diện mẫu của Odoo chuẩn để hiển thị chứng từ kế toán. Việc thiết lập này đảm bảo giao diện hiển thị đúng chuẩn của hệ thống kế toán. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_loan_disbursement.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cách xử lý để đảm bảo hiển thị đúng giao diện chuẩn của O quy trình kế toán. |
| HT-KT-097 | Trường Thanh toán không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_loan_disbursement.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích kỹ thuật hoặc tính toán nội bộ. |
<!-- /model:abstract_loan_disbursement -->

<!-- model:abstract_loan_disbursement_payment_wizard -->
### Thanh toán giải ngân

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-098 | Trường Công ty không hiển thị trên giao diện nhưng được sử dụng để kiểm tra tính hợp lệ của dữ liệu. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_loan_disbursement_payment_wizard.md#trường) | Giữ nguyên vì trường này là biến trung gian để thực hiện các ràng buộc kiểm tra dữ liệu. |
<!-- /model:abstract_loan_disbursement_payment_wizard -->

<!-- model:abstract_loan_interest -->
### Khoản Lãi

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-099 | Hệ thống hiển thị danh sách hóa đơn khi có nhiều hóa đơn liên quan, và hiển thị hóa đơn đơn lẻ khi chỉ có một hóa đơn liên quan. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_loan_interest.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì hành vi này giúp cải thiện trải nghiệm người dùng. |
<!-- /model:abstract_loan_interest -->

<!-- model:abstract_loan_line -->
### Dòng khoản vay

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-100 | Trường Số tiền không xuất hiện trên bất kỳ giao diện nào trong phạm vi quét. | Việc thiếu hiển thị không ảnh hưởng đến tính toán và quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_loan_line.md#trường) | Giữ nguyên vì trường này vẫn cần thiết cho việc lưu trữ và tính toán dữ liệu. |
| HT-KT-101 | Trường Đối tác không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_loan_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các view tùy chỉnh hoặc các chức năng bổ sung trong tương lai. |
| HT-KT-102 | Trường Ngày không xuất hiện trên bất kỳ giao diện nào trong phạm vi quét. | Việc thiếu hiển thị không ảnh hưởng đến tính toán và lưu trữ dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_loan_line.md#trường) | Giữ nguyên vì trường này được sử dụng để tính toán và lưu trữ giá trị cho các trường Ngày thanh toán đầu tiên, Ngày thanh toán cuối cùng và Ngày thanh toán toàn bộ. |
| HT-KT-103 | Trường Ngày thanh toán đầu tiên không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị này không ảnh hưởng đến tính toán của hệ thống. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_loan_line.md#trường) | Giữ nguyên vì trường này được sử dụng để tính toán và lưu trữ dữ liệu. |
<!-- /model:abstract_loan_line -->

<!-- model:abstract_loan_payment -->
### abstract.loan.payment

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:abstract_loan_payment -->

<!-- model:abstract_loan_refund -->
### Chia sẻ logics nghiệp vụ giữa các đồ thuật xuất hoá đơn lãi vay/cho vay

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-104 | Hệ thống thực hiện việc hiển thị danh sách hoặc chi tiết của các bút toán liên quan đến hoàn tiền vay, nhưng khi có một bút toán duy nhất, hệ thống chỉ hiển thị giao diện đơn lẻ thay vì danh sách. | Thay đổi hành vi chuẩn của Odoo để phù thể hợp lý với quy trình nghiệp vụ của Xboss. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_loan_refund.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi được thiết kế chủ đích cho quy trình hoàn tiền. |
<!-- /model:abstract_loan_refund -->

<!-- model:abstract_loan_refund_payment_wizard -->
### Thanh toán hoàn gốc khoản vay

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-105 | Trường Công ty không hiển thị trên giao diện nhưng được sử dụng để kiểm tra tính hợp lệ của dữ liệu. | Hục hệ thống vẫn thực hiện kiểm tra ràng buộc dữ liệu, việc thiếu hiển thị không ảnh hiện thị đến tính toàn vẹn của dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_loan_refund_payment_wizard.md#trường) | Giất giữ nguyên vì trường này là trường tính toán và kiểm tra ràng buộc. |
<!-- /model:abstract_loan_refund_payment_wizard -->

<!-- model:abstract_payment_match -->
### Chia sẻ logics nghiệp vụ giữa các đồ thuật khớp hóa đơn thanh toán

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-106 | Trường Matched Amount không xuất hiện trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_payment_match.md#trường) | Giữ nguyên vì trường này được sử dụng trong logic xử lý dữ liệu ngầm. |
| HT-KT-107 | Trường Tiền tệ không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc chọn Tiền tệ trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_payment_match.md#trường) | Giữ nguyên vì trường này được sử dụng để tính toán và kiểm tra logic nghiệp vụ. |
<!-- /model:abstract_payment_match -->

<!-- model:abstract_refund_payment_match -->
### abstract.refund.payment.match

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-108 | Trường Thanh toán không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường Thanh toán trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_refund_payment_match.md#trường) | Giữ nguyên vì trường này được sử dụng làm nguồn cho các trường liên quan và phục vụ chức năng kiểm tra dữ liệu. |
| HT-KT-109 | Trường Tên không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để phục vụ các ràng buộc kiểm tra dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_refund_payment_match.md#trường) | Giữ nguyên vì trường này được sử dụng trong các ràng buộc kiểm tra số tiền khớp lệnh và loại tiền tệ. |
| HT-KT-110 | Trường Ngày thanh toán không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu trực tiếp trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_refund_payment_match.md#trường) | Giữ nguyên vì trường này được dùng để phục vụ các ràng buộc dữ liệu và kiểm tra logic nghiệp vụ. |
| HT-KT-111 | Trường Tiền tệ không hiển thị trên giao diện người dùng nhưng được sử dụng để kiểm tra tính hợp lệ của số tiền khớp và loại tiền của khoản hoàn trả. | Việc ẩn trường này không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để kiểm tra ràng buộc. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_refund_payment_match.md#trường) | cần hỏi khách |
<!-- /model:abstract_refund_payment_match -->

<!-- model:account_auto_transfer_model_dest_line -->
### Dòng đích của Mô hình kết chuyển tài khoản tự động

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-112 | Trường Thứ tự không xuất hiện trên bất kỳ giao diện nào. | Ảnh hưởng thấp vì đây là trường dữ liệu bổ trợ cho hệ thống. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_auto_transfer_model_dest_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho việc sắp xếp dữ liệu nội bộ. |
| HT-KT-113 | Trường Công ty không xuất hiện trên các giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_auto_transfer_model_dest_line.md#trường) | Giữ nguyên vì trường này được thiết lập để tự động cập nhật từ trường Công ty của mô hình chuyển đổi tự động. |
| HT-KT-114 | Trường Tiền tệ công ty không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để định nghĩa giá trị cho trường Số tiền. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_auto_transfer_model_dest_line.md#trường) | Giữ nguyên vì trường này là trường liên quan và cần thiết để tính toán giá trị tiền tệ. |
<!-- /model:account_auto_transfer_model_dest_line -->

<!-- model:account_auto_transfer_model_src_line -->
### Tài khoản của Nguồn Mô hình kết tài khoản tự động

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-115 | Trường Thứ tự không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_auto_transfer_model_src_line.md#trường) | Giữ nguyên. |
| HT-KT-116 | Trường Mô hình chuyển đổi tự động không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu trực tiếp cho trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_auto_transfer_model_src_line.md#trường) | cần hỏi khách |
| HT-KT-117 | Trường Công ty không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán của hệ thống. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_auto_transfer_model_src_line.md#trường) | Giữ nguyên vì trường này được sử dụng để tính toán và lọc dữ liệu. |
| HT-KT-118 | Trường Mã tiền tố tài khoản không xuất hiện trên giao diện người dùng. | Người dùng không thể nhập hoặc xem thông tin Mã tiền tố tài khoản trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_auto_transfer_model_src_line.md#trường) | Giữ nguyên vì trường này được sử dụng để tính toán và ràng buộc dữ liệu. |
<!-- /model:account_auto_transfer_model_src_line -->

<!-- model:account_business_offset_line -->
### Dòng bù trừ công nợ

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-119 | Trường Business Offset không xuất hiện trên bất kỳ giao diện người dùng nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán hoặc quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_business_offset_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm hoặc các báo cáo. |
| HT-KT-120 | Trường Side không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_business_offset_line.md#trường) | Giúc nguyên vì trường này có thể được sử dụng cho các logic xử lý nội bộ hoặc tính toán trên hệ thống. |
| HT-KT-121 | Trường Journal Item không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_business_offset_line.md#trường) | Giữ nguyên vì trường này được sử dụng làm nguồn cho các trường liên quan và ràng buộc dữ liệu. |
| HT-KT-122 | Trường Chứng từ không xuất hiện trên giao diện người dùng. | Việc thiếu trường này trên giao diện không ảnh hưởng đến tính toán và quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_business_offset_line.md#trường) | Giữ nguyên vì trường này được sử dụng cho mục đích nội bộ hoặc logic xử lý ngầm. |
<!-- /model:account_business_offset_line -->

<!-- model:account_business_offset_type -->
### Loại bù trừ công nợ

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-123 | Trường Business Offsets không xuất hiện trên giao diện người dùng nhưng vẫn cần thiết cho logic xử lý dữ liệu. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_business_offset_type.md#trường) | Giữ nguyên vì trường này phục vụ cho việc tính toán và kiểm tra điều kiện khóa dữ liệu. |
<!-- /model:account_business_offset_type -->

<!-- model:account_edi_replace_invoice_wizard -->
### account.edi.replace.invoice.wizard

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:account_edi_replace_invoice_wizard -->

<!-- model:account_invoice_send -->
### account.invoice.send

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:account_invoice_send -->

<!-- model:account_one_vat_mixin -->
### Xây dựng các phương thức trừu tượng nhằm đảm bảo chỉ có một thuế VAT được lựa chọn.

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:account_one_vat_mixin -->

<!-- model:account_payment_counterpart -->
### Đối ứng thanh toán

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-124 | Trường Label không xuất hiện trên bất kỳ giao diện nào trong phạm vi quét. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị cho người dùng. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_payment_counterpart.md#trường) | Giữ nguyên vì đây là trường bổ trợ cho hệ thống hoặc chưa được sử dụng. |
| HT-KT-125 | Trường Thứ tự không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_payment_counterpart.md#trường) | Giữ nguyên. |
| HT-KT-126 | Trường Dòng bút toán không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_payment_counterpart.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các mục đích nội bộ hoặc hiển thị trên các view khác chưa được quét. |
<!-- /model:account_payment_counterpart -->

<!-- model:account_payment_type -->
### Kiểu thanh toán

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:account_payment_type -->

<!-- model:account_payment_type_line -->
### Dòng loại thanh toán

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-127 | Hệ thống ngăn chặn việc xóa dòng loại thanh toán nếu dòng đó đang được sử dụng trong các chứng từ thanh toán. Khi người dùng thực hiện hành động xóa, hệ thống tự động gỡ bỏ liên kết với sổ nhật ký thay vì xóa bỏ hoàn toàn dữ liệu. | Đảm bảo tính toàn vẹn của liệu dữ liệu lịch sử thanh toán. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_payment_type_line.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là bảo vệ dữ liệu. |
| HT-KT-128 | Trường Tên không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến dữ liệu kế toán hay quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_payment_type_line.md#trường) | Giữ nguyên vì trường này phục vụ mục đích hiển thị và có ràng buộc dữ liệu. |
| HT-KT-129 | Trường Số thứ tự không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_payment_type_line.md#trường) | Giữ nguyên. |
| HT-KT-130 | Trường Loại thanh toán không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_payment_type_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các view cấu hình hoặc báo cáo chưa được quét. |
<!-- /model:account_payment_type_line -->

<!-- model:account_reconcile_abstract -->
### account.reconcile.abstract

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-131 | Trường dữ liệu hiển thị dòng đối chiếu không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này không được sử dụng trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_reconcile_abstract.md#trường) | Giữ nguyên. |
| HT-KT-132 | Trường Thông tin tiện ích dòng đối chiếu không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_reconcile_abstract.md#trường) | Giữ nguyên. |
| HT-KT-133 | Trường Định danh dòng bút toán bổ sung không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị cho người dùng. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_reconcile_abstract.md#trường) | Giữ nguyên vì đây có thể là trường bổ trợ cho các tính toán nội bộ hoặc xử lý dữ liệu phía máy chủ. |
<!-- /model:account_reconcile_abstract -->

<!-- model:account_reconcile_extract_mismatch_wizard -->
### Xác nhận đối soát khi nhãn bóc tách không khớp

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:account_reconcile_extract_mismatch_wizard -->

<!-- model:account_reconcile_wizard -->
### account.reconcile.wizard

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:account_reconcile_wizard -->

<!-- model:account_spread_template_auto -->
### account.spread.template.auto

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-134 | Trường Mẫu phân bổ chi phí và doanh thu không xuất hiện trên bất kỳ giao diện nào. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_spread_template_auto.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm. |
| HT-KT-135 | Trường Công ty không xuất hiện trên bất kỳ giao diện người dùng nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_spread_template_auto.md#trường) | Giữ nguyên. |
| HT-KT-136 | Trường Tên không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_spread_template_auto.md#trường) | cần hỏi khách |
| HT-KT-137 | Trường Sản phẩm không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_spread_template_auto.md#trường) | Giữ nguyên. |
<!-- /model:account_spread_template_auto -->

<!-- model:account_transfer_model -->
### account.transfer.model

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-138 | Trường Thứ tự không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_transfer_model.md#trường) | cần hỏi khách |
<!-- /model:account_transfer_model -->

<!-- model:account_report_import_wizard -->
### account_report.import.wizard

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-139 | Hệ thống sử dụng quyền hệ thống để lấy cấu hình kế toán từ các tham số cấu hình của hệ thống. Việc sử dụng quyền này là cần thiết để truy cập dữ liệu cấu hình chung của công ty. | Việc sử dụng quyền hệ thống không gây ảnh hưởng đến tính toàn vẹn của dữ liệu kế toán. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/account_report_import_wizard.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn của Odoo khi truy cập tham số cấu hình. |
<!-- /model:account_report_import_wizard -->

<!-- model:analytic_plan_fields_mixin -->
### analytic.plan.fields.mixin

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-140 | Hệ thống sử dụng quyền hệ thống để lấy danh sách các kế hoạch phân tích bắt buộc từ mọi công ty. | Hệ thống truy cập dữ liệu từ mọi công ty để thực hiện các phép tính toán liên quan đến kế hoạch phân tích. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/analytic_plan_fields_mixin.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-KT-141 | Trường Tài khoản phân tích không hiển thị trên giao diện người dùng. Trường này được dùng để tìm kiếm và hiển thị quan hệ một-nhiều. | Không ảnh hưởng đến dữ liệu hoặc quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/analytic_plan_fields_mixin.md#trường) | Giết nguyên vì đây là kỹ vào kỹ thuật để hỗ trợ tìm kiếm và hiển thị dữ liệu. |
| HT-KT-142 | Trường Tài khoản phân tích tự động không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ phục vụ mục đích tính toán và tìm kiếm. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/analytic_plan_fields_mixin.md#trường) | cần hỏi khách |
<!-- /model:analytic_plan_fields_mixin -->

<!-- model:approval_support_change_data_wizard_line -->
### approval.support.change.data.wizard.line

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-143 | Trường Dòng chi phí ứng trước không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/approval_support_change_data_wizard_line.md#trường) | Giữ nguyên vì trường này không có trên giao diện nhưng vẫn cần thiết cho các tính toán nội bộ. |
| HT-KT-144 | Trường Tên chi phí không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/approval_support_change_data_wizard_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các logic xử lý ngầm hoặc tính toán. |
<!-- /model:approval_support_change_data_wizard_line -->

<!-- model:approval_support_mapping_payment_wizard -->
### approval.support.mapping.payment.wizard

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:approval_support_mapping_payment_wizard -->

<!-- model:asset_dispose_wizard -->
### asset.dispose.wizard

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:asset_dispose_wizard -->

<!-- model:asset_modify -->
### asset.modify

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:asset_modify -->

<!-- model:asset_revaluation_wizard -->
### asset.revaluation.wizard

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:asset_revaluation_wizard -->

<!-- model:asset_sell_wizard -->
### asset.sell.wizard

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:asset_sell_wizard -->

<!-- model:asset_stock_in_wizard -->
### Nhập kho tài sản

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-145 | Hệ thống thực hiện nhập kho từ Wizard cho quyền hệ thống để lấy thông tin vị trí kho và cập nhật trạng thái sản phẩm. | Hệ thống cập nhật dữ liệu vị trí kho khi thực hiện chuyển đổi trạng thái sản phẩm. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/asset_stock_in_wizard.md#chuỗi-hàm-và-ghi-đè) | Giữên |
<!-- /model:asset_stock_in_wizard -->

<!-- model:borrow_interest_invoicing_wizard -->
### Đồ thuật Tạo Hoá đơn Lãi Vay

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:borrow_interest_invoicing_wizard -->

<!-- model:custom_sign_rule -->
### Quy tắc ký

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-146 | Trường Sử dụng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/custom_sign_rule.md#trường) | Giữ nguyên. |
<!-- /model:custom_sign_rule -->

<!-- model:ir_actions_report_execution -->
### ir.actions.report.execution

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-147 | Hệ thống sử dụng quyền hệ thống để gửi thông báo sau khi in báo cáo, nhằm đảm bảo việc gửi thông báo thành công ngay cả khi có sự cố trong quá trình in. | Việc sử dụng quyền hệ thống là cần thiết để đảm bảo tính toàn vẹn của quy trình gửi thông báo. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/ir_actions_report_execution.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-KT-148 | Hệ thống tự động tìm kiếm và tạo mới kênh thảo luận nhóm cho người dùng dựa nhân danh đối tác liên quan. [Code] | Hệ thống sử dụng quyền hệ thống để truy cập dữ liệu thảo luận chung, cho phép người dùng tìm thấy các kênh thảo luận hiện có thay vì bị giới hạn bởi quy trình tạo mới mặc định. [Code] | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/ir_actions_report_execution.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là xử lý logic nghiệp vụ cụ thể cho báo cấu hình báo cáo. |
| HT-KT-149 | Trường Người tạo không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/ir_actions_report_execution.md#trường) | Giữ nguyên vì trường này chỉ phục vụ cho mục đích kỹ thuật hoặc lịch sử hệ thống. |
| HT-KT-150 | Trường Ngày tạo không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để ghi nhận thời điểm tạo bản ghi. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/ir_actions_report_execution.md#trường) | Giữ nguyên. |
| HT-KT-151 | Trường Báo cáo không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/ir_actions_report_execution.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc xử lý dữ liệu ngầm. |
<!-- /model:ir_actions_report_execution -->

<!-- model:lend_interest_invoicing_wizard -->
### Đồ thuật Xuất hoá đơn Lãi Cho vay

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:lend_interest_invoicing_wizard -->

<!-- model:link_loan_disbursement_wizard -->
### Gắn giải ngân đã có

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:link_loan_disbursement_wizard -->

<!-- model:loan_borrow_disbursement_payment_match -->
### Khớp thanh toán giải ngân vay

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-152 | Trường Giải ngân không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_disbursement_payment_match.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong nội bộ hệ thống hoặc cho các chức năng không hiển thị trực tiếp trên giao diện. |
| HT-KT-153 | Trường Mã đơn hàng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_disbursement_payment_match.md#trường) | Giữ nguyên vì trường này được định nghĩa để phục vụ mục đích nội bộ hoặc tính toán liên quan. |
<!-- /model:loan_borrow_disbursement_payment_match -->

<!-- model:loan_borrow_disbursement_payment_wizard -->
### Wizard thanh toán giải ngân vay

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:loan_borrow_disbursement_payment_wizard -->

<!-- model:loan_borrow_refund_payment_match -->
### Khớp khoản thanh toán hoàn gốc khoản vay

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-154 | Trường Refund không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường Refund. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_refund_payment_match.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các logic xử lý ngầm. |
| HT-KT-155 | Trường Mã giải ngân không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_refund_payment_match.md#trường) | Giữ nguyên. |
| HT-KT-156 | Trường Mã đơn hàng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được sử dụng trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_refund_payment_match.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm. |
<!-- /model:loan_borrow_refund_payment_match -->

<!-- model:loan_borrow_refund_payment_wizard -->
### Wizard thanh toán hoàn gốc khoản vay

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:loan_borrow_refund_payment_wizard -->

<!-- model:loan_disbursement_cancel_wizard -->
### Hủy giải ngân khế ước

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:loan_disbursement_cancel_wizard -->

<!-- model:loan_disbursement_payment -->
### Thanh toán Giải ngân

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-157 | Trường Công ty không xuất hiện trên giao diện người dùng. | Việc thiếu hiển thị không ảnh hưởng đến tính toán và quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_disbursement_payment.md#trường) | Giữ nguyên vì trường này được dùng để lưu trữ dữ liệu và phục vụ tính toán nội bộ. |
<!-- /model:loan_disbursement_payment -->

<!-- model:loan_floating_rate -->
### Các dòng Lãi suất thả nổi

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-158 | Trường Lãi suất không xuất hiện trên giao diện người dùng. | Người dùng không thể xem hoặc nhập liệu trực tiếp cho trường Lãi suất trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_floating_rate.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc tính toán. |
| HT-KT-159 | Trường Có hiệu lực từ không xuất hiện trên giao diện người dùng. | Người dùng không thể nhập liệu hoặc xem thông tin tại trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_floating_rate.md#trường) | Giữ nguyên vì trường này được sử dụng trong tính toán và ràng buộc dữ liệu. |
| HT-KT-160 | Trường Ngày hết hạn không xuất hiện trên giao diện người dùng. | Việc thiếu trường này trên giao diện không ảnh hưởng đến tính toán và lưu trữ dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_floating_rate.md#trường) | Giữ nguyên vì trường này được sử dụng để tính toán và hiển thị tên hiển thị của bản ghi. |
| HT-KT-161 | Trường Loại ngày tính lãi không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để tính toán và hiển thị tên. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_floating_rate.md#trường) | Giữ nguyên vì trường này phục vụ việc tính toán ngày đến và hiển thị tên hiển thị. |
<!-- /model:loan_floating_rate -->

<!-- model:loan_interest_rate_type -->
### Kiểu Lãi suất

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-162 | Trường Loại loại lãi suất hết hạn không xuất hiện trên giao diện người dùng. | Người dùng không thể nhập liệu hoặc xem thông tin tại trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_interest_rate_type.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các view tùy chỉnh hoặc quy trình nghiệp vụ chưa được hiển thị. |
<!-- /model:loan_interest_rate_type -->

<!-- model:loan_lend_disbursement_payment_match -->
### Khớp khoản thanh toán Giản ngân Cho Vay

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-163 | Trường Disbursement không xuất hiện trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lend_disbursement_payment_match.md#trường) | Giữ nguyên vì trường lịu chỉ dùng cho mục đích nội bộ hoặc logic xử lý ngầm. |
| HT-KT-164 | Trường Mã đơn hàng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lend_disbursement_payment_match.md#trường) | Giữ nguyên. |
<!-- /model:loan_lend_disbursement_payment_match -->

<!-- model:loan_lend_disbursement_payment_wizard -->
### Đồ thuật Thanh toán Giải ngân Cho vay

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:loan_lend_disbursement_payment_wizard -->

<!-- model:loan_lend_refund_payment_match -->
### Khớp khoản thanh toán hoàn gốc cho vay

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-165 | Trường Refund không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lend_refund_payment_match.md#trường) | Giữ nguyên. |
| HT-KT-166 | Trường Mã giải ngân không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lend_refund_payment_match.md#trường) | Giữ nguyên. |
| HT-KT-167 | Trường Mã đơn hàng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lend_refund_payment_match.md#trường) | Giữ nguyên. |
<!-- /model:loan_lend_refund_payment_match -->

<!-- model:loan_lend_refund_payment_wizard -->
### Đồ thuật Thanh toán Hoàn gốc cho vay

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:loan_lend_refund_payment_wizard -->

<!-- model:loan_mixin -->
### loan.mixin

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-168 | Trường Trạng thái hiện chưa xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường Trạng thái. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_mixin.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các view cấu hình hoặc view nội bộ. |
| HT-KT-169 | Trường Tiền tệ không xuất hiện trên giao diện người dùng. | Việc thiếu trường này trên giao diện không ảnh hưởng đến tính toán và xử lý dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_mixin.md#trường) | Giữ nguyên vì trường này chỉ dùng để phục vụ tính toán nội bộ. |
| HT-KT-170 | Trường Công ty không xuất hiện trên bất kỳ giao diện người dùng nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_mixin.md#trường) | Giữ nguyên. |
<!-- /model:loan_mixin -->

<!-- model:loan_payment_report -->
### loan.payment.report

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-171 | Trường Ngày không xuất hiện trên bất kỳ giao diện nào đã quét. | Việc thiếu hiển thị trường này không ảnh hưởng đến tính toán hoặc dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_payment_report.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các báo cáo hoặc giao diện chưa được quét. |
| HT-KT-172 | Trường Người dùng không xuất hiện trên bất kỳ giao diện nào trong báo cáo thanh toán khoản vay. | Việc thiếu hiển thị không ảnh hưởng đến tính toán và dữ liệu của báo cáo. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_payment_report.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc báo cáo chi tiết chưa được kích hoạt. |
| HT-KT-173 | Trường Mô tả không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán hoặc dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_payment_report.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc báo cáo. |
| HT-KT-174 | Trường Đối tác không xuất hiện trên bất kỳ giao diện nào. | Ảnh hưởng thấp vì đây là trường dữ liệu bổ sung cho báo cáo. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_payment_report.md#trường) | Giữ nguyên vì trường này phục vụ cho việc truy vấn dữ liệu báo cáo. |
<!-- /model:loan_payment_report -->

<!-- model:loan_refund_payment -->
### Thanh toán Hoàn gốc Khoản vay

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-175 | Trường Công ty không xuất hiện trên các giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này được thiết lập để tự động cập nhật từ sổ nhật ký. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_refund_payment.md#trường) | Giữ nguyên vì trường này phục vụ việc lưu trữ dữ liệu nội bộ. |
<!-- /model:loan_refund_payment -->

<!-- model:loan_report -->
### Phân tích Vay/Cho vay

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-176 | Trường Trạng thái không xuất hiện trên giao diện người dùng. | Ảnh hưởng đến hiển thị thông tin trên báo cáo. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_report.md#trường) | Giữ nguyên vì trường này được định nghĩa để phục vụ việc truy vấn dữ liệu cho báo cáo. |
<!-- /model:loan_report -->

<!-- model:payme_customer -->
### payme.customer

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-177 | Trường Đối tác (Odoo) hiện không hiển thị trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này được sử dụng để ràng buộc dữ liệu duy nhất. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/payme_customer.md#trường) | cần hỏi khách |
| HT-KT-178 | Trường PayME Connector hiện không có trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để lưu trữ thông tin liên kết với cổng thanh toán. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/payme_customer.md#trường) | Giữ nguyên vì trường này cần thiết cho logic xử lý dữ liệu phía sau. |
| HT-KT-179 | Trường Mã khách hàng PayME không xuất hiện trên giao diện người dùng. | Người dùng không thể nhập liệu hoặc xem thông tin Mã khách hàng PayME trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/payme_customer.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các quy trình xử lý ngầm hoặc tích hợp hệ thống. |
| HT-KT-180 | Trường Họ tên trên PayME không xuất hiện trên giao diện người dùng. | Người dùng không thể xem hoặc nhập liệu trực tiếp trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/payme_customer.md#trường) | Giữ nguyên vì trường này chỉ dùng để lưu trữ thông tin từ kết nối PayME. |
<!-- /model:payme_customer -->

<!-- model:payment_provider_supported_currency_map -->
### Ánh xạ tiền tệ hỗ trợ bởi NCC dịch vụ thanh toán

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-181 | Trường Provider không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được sử dụng trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/payment_provider_supported_currency_map.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc logic xử lý ngầm. |
| HT-KT-182 | Trường Loại tiền tệ được định nghĩa nhưng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để tính toán và hiển thị tên hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/payment_provider_supported_currency_map.md#trường) | Giữ nguyên vì trường này cần thiết cho việc tính toán và hiển thị tên hiển thị. |
<!-- /model:payment_provider_supported_currency_map -->

<!-- model:re_loan_bank_advice -->
### re.loan.bank.advice

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:re_loan_bank_advice -->

<!-- model:re_loan_bank_advice_import_line -->
### re.loan.bank.advice.import.line

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-183 | Trường Ghi chú không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/re_loan_bank_advice_import_line.md#trường) | Giữ nguyên. |
| HT-KT-184 | Trường Ngày lãi suất không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/re_loan_bank_advice_import_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các tiến trình xử lý ngầm. |
| HT-KT-185 | Trường Gốc chưa xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/re_loan_bank_advice_import_line.md#trường) | Giữ nguyên. |
| HT-KT-186 | Trường Lãi suất không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/re_loan_bank_advice_import_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các xử lý logic nội bộ. |
<!-- /model:re_loan_bank_advice_import_line -->

<!-- model:re_loan_bank_advice_import_wizard -->
### re.loan.bank.advice.import.wizard

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:re_loan_bank_advice_import_wizard -->

<!-- model:re_loan_bank_advice_line -->
### re.loan.bank.advice.line

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-187 | Trường Ngày lãi suất không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán hoặc dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/re_loan_bank_advice_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc chưa được triển khai giao diện. |
| HT-KT-188 | Trường Lãi suất không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này không được sử dụng trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/re_loan_bank_advice_line.md#trường) | Giữ nguyên vì trường này không ảnh hưởng đến chức năng hệ thống. |
<!-- /model:re_loan_bank_advice_line -->

<!-- model:re_loan_link_payment_wizard -->
### re.loan.link.payment.wizard

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:re_loan_link_payment_wizard -->

<!-- model:re_loan_note_interest_line -->
### re.loan.note.interest.line

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:re_loan_note_interest_line -->

<!-- model:reconciliation_ai_provider -->
### Nhà cung cấp AI

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-189 | Hệ thống xử lý lỗi khi gọi API của nhà cung cấp AI bằng cách cố gắng trích xuất thông tin thời gian chờ lại từ tiêu đề phản hồi của nhà cung cấp. Nếu không tìm thấy thông tin hoặc gặp lỗi định dạng, hệ thống bỏ qua và trả về giá trị trống. | Việc bỏ qua lỗi định dạng không làm mất dữ liệu kế toán, nhưng có thể khiến hệ thống không lấy được thời gian chờ tối ưu. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/reconciliation_ai_provider.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-KT-190 | Hệ thống sử dụng quyền hệ thống để lấy cấu hình API Key của OpenAI từ tham số cấu hình hệ thống. | Việc sử dụng quyền hệ thống ở đây là cần thiết để truy cập dữ liệu cấu hình bảo mật. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/reconciliation_ai_provider.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
<!-- /model:reconciliation_ai_provider -->

<!-- model:report_l10n_vn_common -->
### report.l10n_vn.common

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:report_l10n_vn_common -->

<!-- model:report_l10n_vn_stock_common -->
### report.l10n_vn_stock.common

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:report_l10n_vn_stock_common -->

<!-- model:report_l10n_vn_xb_report_account_move_journal_entry -->
### report.l10n_vn_xb.report_account_move_journal_entry

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:report_l10n_vn_xb_report_account_move_journal_entry -->

<!-- model:report_l10n_vn_xb_report_account_move_payment_receipt -->
### report.l10n_vn_xb.report_account_move_payment_receipt

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:report_l10n_vn_xb_report_account_move_payment_receipt -->

<!-- model:report_l10n_vn_xb_report_account_payment -->
### report.l10n_vn_xb.report_account_payment

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:report_l10n_vn_xb_report_account_payment -->

<!-- model:report_l10n_vn_xb_stock_reports_report_c200_s10dn -->
### report.l10n_vn_xb_stock_reports.report_c200_s10dn

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-191 | Hệ thống sử dụng quyền hệ thống để đọc tên của Vị trí kho và Loại phiếu xuất nhập kho khi lập báo cáo. | Việc sử dụng quyền hệ thống đảm bảo báo cáo hiển thị đầy đủ dữ liệu từ các vị trí kho và loại phiếu mà người dùng không có quyền truy cập trực tiếp. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/report_l10n_vn_xb_stock_reports_report_c200_s10dn.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi cần thiết để tổng hợp dữ liệu báo cáo. |
<!-- /model:report_l10n_vn_xb_stock_reports_report_c200_s10dn -->

<!-- model:report_l10n_vn_xb_stock_reports_report_c200_s11dn -->
### report.l10n_vn_xb_stock_reports.report_c200_s11dn

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:report_l10n_vn_xb_stock_reports_report_c200_s11dn -->

<!-- model:report_l10n_vn_xb_stock_reports_report_c200_s12dn -->
### report.l10n_vn_xb_stock_reports.report_c200_s12dn

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-192 | Hệ thống sử dụng quyền hệ thống để đọc tên của Vị trí kho và Loại phiếu xuất nhập kho khi hiển thị báo cáo. | Hệ thống hiển thị dữ liệu từ các bản ghi mà người dùng không có quyền truy cập trực tiếp. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/report_l10n_vn_xb_stock_reports_report_c200_s12dn.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
<!-- /model:report_l10n_vn_xb_stock_reports_report_c200_s12dn -->

<!-- model:report_l10n_vn_xb_stock_reports_report_c99_s10dn -->
### report.l10n_vn_xb_stock_reports.report_c99_s10dn

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-193 | Hệ thống sử dụng quyền hệ thống để truy cập tài khoản định giá hàng tồn kho của danh mục sản phẩm khi thực hiện báo cáo. | Việc sử dụng quyền hệ thống đảm bảo dữ liệu báo cáo được trích xuất đầy đủ từ các danh mục sản phẩm thuộc các công ty khác nhau. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/report_l10n_vn_xb_stock_reports_report_c99_s10dn.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi cần thiết để truy cập dữ liệu đa công ty. |
| HT-KT-194 | Hệ thống sử dụng quyền hệ thống để truy cập danh sách vị trí kho và lọc các vị trí nội bộ. | Việc sử dụng quyền hệ thống đảm bảo dữ liệu vị trí kho được lấy đầy đủ từ nhiều nguồn khác nhau. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/report_l10n_vn_xb_stock_reports_report_c99_s10dn.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi cần thiết để truy cập dữ liệu báo cáo. |
| HT-KT-195 | Hệ thống sử dụng quyền hệ thống để truy vấn các bút toán kế toán của các chuyển động động kho, chuyển động kho, nhằm xác hiện định các tài khoản đối ứng của các bút toán kế toán của chuyển động kho. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/report_l10n_vn_xb_stock_reports_report_c99_s10dn.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi cần thiết để lấy dữ liệu báo báo cáo. |
| HT-KT-196 | Hệ thống sử dụng quyền hệ thống để truy cập thông tin đối tác của công ty, đảm bảo dữ liệu hiển thị chính xác khi có sự khác biệt về quyền truy cập giữa các công ty. | Việc sử dụng quyền hệ thống ở đây là cần thiết để lấy thông tin đối tác và địa chỉ của công ty, không gây rủi ro bảo mật. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/report_l10n_vn_xb_stock_reports_report_c99_s10dn.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
<!-- /model:report_l10n_vn_xb_stock_reports_report_c99_s10dn -->

<!-- model:report_l10n_vn_xb_stock_reports_report_stockinout -->
### report.l10n_vn_xb_stock_reports.report_stockinout

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-197 | Hệ thống sử dụng quyền hệ thống để đọc tên hiển thị của địa điểm kho trong báo cáo nhập xuất tồn. | Hường dữ liệu hiển thị đầy đủ, tránh lỗi hiển thị khi người dùng không có quyền truy cập trực tiếp vào địa điểm kho. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/report_l10n_vn_xb_stock_reports_report_stockinout.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là kỹ thuật xử lý hiển thị báo cáo. |
<!-- /model:report_l10n_vn_xb_stock_reports_report_stockinout -->

<!-- model:report_template_parameter -->
### report.template.parameter

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:report_template_parameter -->

<!-- model:report_xb_approval_document_report_report_xb_approval_summary -->
### report.xb_approval_document_report.report_xb_approval_summary

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:report_xb_approval_document_report_report_xb_approval_summary -->

<!-- model:sign_item -->
### Các trường cần ký trên tài liệu

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-198 | Trường Lựa chọn lựa chọn không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_item.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các mục đích kỹ thuật hoặc mở rộng trong tương lai. |
| HT-KT-199 | Trường Tên trường không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán kế toán hoặc quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_item.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các mục đích kỹ thuật hoặc báo cáo nội bộ. |
| HT-KT-200 | Trường Căn chỉnh không xuất hiện trên bất kỳ giao diện nào. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_item.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các mục đích kỹ thuật hoặc ẩn. |
<!-- /model:sign_item -->

<!-- model:sign_item_option -->
### Tùy chọn của một trường lựa chọn

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:sign_item_option -->

<!-- model:sign_item_type -->
### Mục chữ ký Loại

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:sign_item_type -->

<!-- model:sign_log -->
### Lịch sử truy cập yêu cầu chữ ký

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-201 | Hệ thống sử dụng quyền hệ thống để truy vấn dữ liệu lịch sử hoạt động của yêu cầu ký trước khi tính toán mã băm cho nội dung ký. | Việc sử dụng quyền hệ thống đảm bảo hệ thống có thể truy cập được các bản ghi lịch sử hoạt động trước đó để so sánh và tạo mã băm. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_log.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là logic nghiệp vụ cần thiết để xác định mã băm của nội dung ký. |
| HT-KT-202 | Trường Mã yêu cầu ký không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu trường này trên giao diện không ảnh hưởng đến tính năng hệ thống. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_log.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc xử lý logic nghiệp vụ. |
| HT-KT-203 | Trường Mã định danh mục ký yêu cầu không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toàn vẹn của dữ liệu hay quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_log.md#trường) | Giữ nguyên vì trường này không có trên giao diện nhưng vẫn cần thiết cho các xử lý nội bộ. |
| HT-KT-204 | Trường Người dùng không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này không được sử dụng trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_log.md#trường) | Giữ nguyên. |
<!-- /model:sign_log -->

<!-- model:sign_request_item_value -->
### Mục chữ ký Giá trị

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-205 | Trường Signature Request item chưa được hiển thị trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_request_item_value.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong logic xử lý ngầm hoặc trên các view khác chưa được quét. |
| HT-KT-206 | Trường Signature Item chưa được hiển thị trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_request_item_value.md#trường) | Giữ nguyên |
| HT-KT-207 | Trường Yêu cầu ký duyệt không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_request_item_value.md#trường) | Giữ nguyên vì trường này là trường liên quan và chỉ dùng để lưu trữ hoặc xử lý logic nội bộ. |
| HT-KT-208 | Trường Giá trị không xuất hiện trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/sign_request_item_value.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các chức năng ẩn hoặc xử lý nội bộ. |
<!-- /model:sign_request_item_value -->

<!-- model:sign_template_tag -->
### Thẻ mẫu chữ ký

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:sign_template_tag -->

<!-- model:workflow_adjust_approved_amount_wizard_line -->
### Dòng hướng dẫn điều chỉnh số tiền đã phê duyệt

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-209 | Trường Mã tham chiếu không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu cho trường Mã tham chiếu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/workflow_adjust_approved_amount_wizard_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong logic xử lý dữ liệu ngầm. |
| HT-KT-210 | Trường Nhà cung cấp không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/workflow_adjust_approved_amount_wizard_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các logic xử lý ngầm hoặc trên các view khác chưa được quét. |
<!-- /model:workflow_adjust_approved_amount_wizard_line -->

<!-- model:xb_approval_summary_print_wizard -->
### Tùy chọn in Tóm tắt phê duyệt (thử)

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-211 | Hệ thống sử dụng tham chiếu cứng đến báo cáo tổng hợp phê duyệt để hiển thị bản xem trước trong trình duyệt. | Việc sử dụng tham chiếu cứng có thể gây khó khăn khi nâng cấp hoặc thay đổi cấu hình báo cáo. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_approval_summary_print_wizard.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là logic xử lý hiển thị bản xem trước của trình duyệt (live preview) cho trình duyệt xem trước báo cáo. |
| HT-KT-212 | Hệ thống sử dụng tham chiếu cứng đến hành động báo cáo để thực hiện tải xuống PDF từ trình duyệt. | Việc sử dụng tham chiếu cứng có thể gây khó khăn khi nâng cấp hoặc thay đổi cấu hình báo cáo. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_approval_summary_print_wizard.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì hành vi này là cố ý để đảm bảo trình duyệt tải xuống trực tiếp thay vì hiển thị trong iframe của web client. |
<!-- /model:xb_approval_summary_print_wizard -->

<!-- model:xb_bank_gateway_account -->
### xb.bank.gateway.account

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-213 | Trường Kết nối cổng thanh toán không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_gateway_account.md#trường) | Giữ nguyên. |
| HT-KT-214 | Trường Số tài khoản không xuất hiện trên các giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_gateway_account.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc xử lý dữ liệu ngầm. |
| HT-KT-215 | Trường Tên ngân hàng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_gateway_account.md#trường) | Giữ nguyên. |
| HT-KT-216 | Trường Tài khoản sổ cái không xuất hiện trên bất kỳ giao diện nào. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_gateway_account.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm. |
<!-- /model:xb_bank_gateway_account -->

<!-- model:xb_bank_gateway_connector -->
### xb.bank.gateway.connector

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-217 | Hệ thống sử dụng quyền hệ thống để lấy URL gốc của trang web từ cấu hình hệ thống. | Việc sử dụng quyền hệ thống ở đây chỉ để truy cập thông tin cấu hình chung của công ty và không ảnh hưởng đến dữ liệu nghiệp vụ. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_gateway_connector.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn để lấy thông tin cấu hình hệ thống. |
| HT-KT-218 | Trường Công ty không xuất hiện trên các giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này được thiết lập mặc định theo công ty hiện tại của người dùng. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_gateway_connector.md#trường) | Giữ nguyên vì trường này là bắt buộc và tự động lấy giá trị từ môi trường hệ thống. |
| HT-KT-219 | Trường nhật ký kết nối không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_gateway_connector.md#trường) | Giữ nguyên. |
| HT-KT-220 | Trường Khóa công khai PayME (RSA) hiện không có trên giao diện người dùng. | Người dùng không thể nhập hoặc xem thông tin khóa công khai của PayME. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_gateway_connector.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các tác vụ xử lý ngầm hoặc tích hợp hệ thống. |
<!-- /model:xb_bank_gateway_connector -->

<!-- model:xb_bank_ingestion_log -->
### xb.bank.ingestion.log

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-221 | Trường Tên không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để hiển thị tên định danh cho bản ghi. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_ingestion_log.md#trường) | Giữ nguyên. |
| HT-KT-222 | Trường Mã lô nhập khẩu không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_ingestion_log.md#trường) | Giữ nguyên vì trường này không được sử dụng trên giao diện. |
| HT-KT-223 | Trường Công ty không xuất hiện trên các giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để lưu trữ dữ liệu nội bộ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_ingestion_log.md#trường) | Giữ nguyên. |
<!-- /model:xb_bank_ingestion_log -->

<!-- model:xb_bank_statement_format -->
### xb.bank.statement.format

Chưa có phát hiện nào qua bước xét lại code. [Code]
<!-- /model:xb_bank_statement_format -->

<!-- model:xb_bank_statement_import_line -->
### xb.bank.statement.import.line

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-224 | Trường Mã lô nhập khẩu không xuất hiện trên giao diện người dùng. | Việc thiếu trường này trên giao diện không ảnh hưởng đến tính toán và lưu trữ dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_statement_import_line.md#trường) | Giữ nguyên vì trường này được sử dụng để liên kết với Mã lô nhập khẩu và xác định loại tiền tệ, công ty và khóa trùng. |
| HT-KT-225 | Trường thứ tự không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_statement_import_line.md#trường) | Giữ nguyên. |
| HT-KT-226 | Trường Ngày giao dịch không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu trực tiếp trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_statement_import_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc xử lý dữ liệu từ file nhập. |
| HT-KT-227 | Trường Ngày giá trị không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_statement_import_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc xử lý dữ liệu ngầm. |
<!-- /model:xb_bank_statement_import_line -->
