---
title: Hợp đồng
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.contract
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Hợp đồng

Hợp đồng là chứng từ dùng để quản lý thông tin chi tiết về thỏa thuận lao động giữa công ty và nhân viên. Nhân viên phụ trách quản lý hợp đồng sử dụng chứng từ này để theo dõi trạng thái hợp đồng, thời gian làm việc, và mức lương cơ bản. Hệ thống cho phép quản lý các trạng thái Mới, Đang chạy, Đã hết hạn và Đã hủy.

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quản lý các loại hợp đồng
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Mới -> Đang chạy -> Đã hết hạn / Đã hủy
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Danh sách hợp đồng, Xem yêu cầu ký, Xem hợp đồng gốc, Xem đánh giá, Xem đề xuất, Generate Offer, Danh sách nghỉ phép, Xem kế hoạch tăng ca, Xem phiếu lương, View Registers, Click to generate missing Payroll Contribution Registers from Contract Information, Danh sách phụ lục, Contract Renewal, Contract Termination, Create Appendix, Update Data
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Recruitment

## Hỏi đáp nhanh

#### Hợp đồng: Làm thế nào để chấm dứt hợp đồng?
Cách hỏi khác: Cách chấm dứt hợp đồng; Làm sao để chấm dứt hợp đồng?
Nhấn nút Contract Termination khi Trạng thái khác Đang chạy hoặc Trạng thái kanban là Xanh lá. Xác nhận thông báo "Are you sure you want to terminate this contract?". Hệ thống cập nhật Trạng thái kanban.
Xem mục Chấm dứt hợp đồng.

#### Hợp đồng: Làm thế nào để tạo phụ lục mới?
Cách hỏi khác: Cách tạo phụ lục; Làm sao để tạo phụ lục?
Nhấn nút Create Appendix khi Trạng thái khác Đã hết hạn hoặc Is an Appendix. Hệ thống hiển thị thông báo xác nhận "Are you sure you want to create an appendix?" (nếu điều kiện thỏa mãn). Hệ thống tạo mới phụ lục.
Xem mục Tạo phụ lục.

#### Hợp đồng: Làm thế nào để cập nhật dữ liệu hợp đồng?
Cách hỏi khác: Cách cập nhật dữ liệu; Làm sao để cập nhật dữ liệu?
Chọn hợp đồng có Trạng thái không thuộc [Đang chạy, Đã hết hạn]. Nhấn nút Update Data. Hệ thống cập nhật thông tin hợp đồng.
Xem mục Cập nhật dữ liệu.

#### Hợp đồng: Tại sao không thể cập nhật dữ liệu khi hợp đồng đang chạy?
Cách hỏi khác: Tại sao không cập nhật được khi đang chạy?; Tại sao không sửa được dữ liệu?
Hệ thống chỉ cho phép cập nhật dữ liệu khi Trạng thái không thuộc [Đang chạy, Đã hết hạn].
Xem mục Cập nhật dữ liệu.

#### Hợp đồng: Làm thế nào để xem danh sách nghỉ phép?
Cách hỏi khác: Cách xem danh sách nghỉ phép; Làm sao để xem nghỉ phép?
Nhấn nút Danh sách nghỉ phép khi không Phân bổ.
Xem mục Xem và quản lý thông tin liên quan.

#### Hợp đồng: Làm thế nào để chấm dứt hợp đồng?
Cách hỏi khác: Chấm dứt hợp đồng như thế nào?; Cách chấm dứt hợp đồng?
Chọn hợp đồng cần chấm dứt. Nhấn nút Contract Termination khi Trạng tạo khác Đang chạy hoặc Trạng thái kanban là Xanh lá. Xác nhận thông báo "Are you sure you want to terminate this contract?". Hệ thống cập nhật Trạng thái kanban.
Xem mục Chấm dứt hợp đồng.

#### Hợp đồng: Làm thế nào để tạo phụ lục hợp đồng?
Cách hỏi khác: Tạo phụ lục như thế nào?; Cách tạo phụ lục?
Chọn hợp đồng hoặc phụ lục hiện có. Nhấn nút Create Appendix khi Trạng thái khác Đã hết hạn hoặc Is an Appendix. Hệ thống hiển thị thông báo xác nhận "Are you sure you want to create an appendix?" (nếu điều kiện thỏa mãn). Hệ thống tạo mới phụ lục.
Xem mục Tạo phụ lục.

#### Hợp đồng: Làm thế nào để cập nhật dữ liệu hợp đồng?
Cách hỏi khác: Cập nhật dữ liệu hợp đồng như thế nào?; Cách cập nhật dữ liệu?
Chọn hợp đồng có Trạng thái không thuộc [Đang chạy, Đã hết hạn]. Nhấn nút Update Data. Hệ thống cập nhật thông tin hợp đồng.
Xem mục Cập nhật dữ liệu.

#### Hợp đồng: Làm thế nào để tạo đề xuất lương?
Cách hỏi khác: Tạo đề xuất lương như thế nào?; Cách tạo đề xuất lương?
Nhấn nút Generate Offer khi không Nhân viên.
Xem mục Xem và quản lý thông tin liên quan.

#### Hợp đồng: Làm thế nào để xem danh sách nghỉ phép?
Cách hỏi khác: Xem danh sách nghỉ phép như thế nào?; Cách xem danh sách nghỉ phép?
Nhấn nút Danh sách nghỉ phép khi không Phân bổ.
Xem mục Xem và quản lý thông tin liên quan.

#### Hợp đồng: Làm thế nào để tạo sổ đóng góp lương còn thiếu?
Cách hỏi khác: Tạo sổ đóng góp lương còn thiếu như thế nào?; Cách tạo sổ đóng góp lương còn thiếu?
Nhấn nút Click to generate missing Payroll Contribution Registers from Contract Information khi không Kiểu đóng góp từ lương.
Xem mục Xem và quản lý thông tin liên quan.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

Truy cập vào menu Recruitment ‣ Contracts để quản lý các loại hợp đồng.

Các danh mục cần khai báo trước khi sử dụng:
- Loại cấu trúc lương
- Nhân viên
- Bộ phận
- Chức vụ
- Thời gian làm việc
- Công ty
- Quốc gia công ty
- Kiểu Hợp đồng
- Tiền tệ
- Chịu trách nhiệm
- Địa chỉ liên hệ
- Ký tên
- Shift Rotation Rule
- Begin Rule Line
- Hợp đồng ban đầu
- Ứng viên
- Hợp đồng mẫu
- Mẫu tài liệu hợp đồng mới
- Mẫu tài liệu cập nhật hợp đồng
- Phân bổ
- Cấu trúc lương
- Cấu trúc Lương tháng 13
- Quy tắc thuế
- Parent Contract
- Base Contract

Tham số cần bật: chưa xác định [?]

Cách cấp số chứng từ: không có.

## Quy trình

Mới -> Đang chạy -> Đã hết hạn / Đã hủy

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Mới | Đang chạy | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Đang chạy | Đã hết hạn | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Đang chạy | Đã hủy | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Mới | Đang chạy | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Đang chạy | Đã hết hạn | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Đang chạy | Đã hủy | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

Các bước chính của chức năng:
1. Xem danh sách hợp đồng khi Số lượng hợp đồng là 0.
2. Xem các yêu cầu ký khi Số yêu cầu ký là 0.
3. Xem hợp đồng gốc khi không Hợp đồng ban đầu hoặc Hợp đồng gốc có phải là mẫu hợp đồng không?
4. Xem các đánh giá hợp đồng khi không Nhân viên hoặc Số hợp đồng đề xuất là 0.
5. Xem các đề xuất khi Số đề xuất lương là 0.
6. Tạo đề xuất lương khi không Nhân viên.
7. Xem danh sách nghỉ phép khi không Phân bổ.
8. Xem kế hoạch làm thêm giờ luôn.
9. Xem phiếu lương luôn.
10. Xem đăng ký luôn.
11. Nhấp để tạo Đăng ký Đóng góp lương còn thiếu từ Thông tin Hợp đồng khi không Kiểu đóng góp từ lương.
12. Tạo Phụ lục khi Is an Appendix. Hệ thống yêu cầu xác nhận: Are you sure you want to create an appendix?
13. Xem danh sách phụ lục theo điều kiện trên màn hình.
14. Gia hạn hợp đồng khi không Ngày kết thúc hoặc (Trạng thái khác Đang chạy hoặc Trạng thái kanban khác Đỏ) và Trạng thái khác Đã hết hạn. Hệ thống yêu cầu xác nhận: Are you sure you want to renew the contract for this employee?
15. Chấm dứt hợp đồng khi Trạng thái khác Đang chạy hoặc Trạng thái kanban là Xanh lá. Hệ thống yêu cầu xác nhận: Are you sure you want to terminate this contract? Nút này cập nhật trường Trạng thái kanban.
16. Tạo Phụ lục khi Trạng thái khác Đã hết hạn hoặc Is an Appendix.
17. Cập nhật dữ liệu khi Trạng thái không thuộc [Đang chạy, Đã hết hạn].

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Chọn mục Contracts từ menu.
2. Nhấn nút Danh sách hợp đồng khi Số lượng hợp đồng là 0.
3. Nhập các thông tin bắt buộc:
    - Tên hợp đồng
    - Loại cấu trúc lương
    - Ngày bắt đầu
    - Lương cơ bản
    - Công ty
    - Kiểu Hợp đồng
    - Chế độ chấm công
    - Địa chỉ liên hệ
    - Chế độ
    - Chế độ tiền cơ sở tính tăng ca
    - Chính sách thuế TNCN
    - Chế độ tính lương
4. Hệ thống tạo mới hợp đồng.

### Gia hạn hợp đồng
1. Chọn hợp đồng cần gia hạn.
2. Nhấn nút Contract Renewal khi Ngày kết thúc hoặc (Trạng thái khác Đang chạy hoặc Trạng thái kanban khác Đỏ) và Trạng thái khác Đã hết hạn.
3. Xác nhận thông báo "Are you sure you want to renew the contract for this employee?".
4. Hệ thống cập nhật thời hạn hợp đồng.

### Chấm dứt hợp đồng
1. Chọn hợp đồng cần chấm dứt.
2. Nhấn nút Contract Termination khi Trạng tạo khác Đang chạy hoặc Trạng thái kanban là Xanh lá.
3. Xác nhận thông báo "Are you sure you want to terminate this contract?".
4. Hệ thống cập nhật Trạng thái kanban.

### Tạo phụ lục
1. Chọn hợp đồng hoặc phụ lục hiện có.
2. Nhấn nút Create Appendix khi Trạng thái khác Đã hết hạn hoặc Is an Appendix.
3. Hệ thống hiển thị thông báo xác nhận "Are you sure you want to create an appendix?" (nếu điều kiện thỏa mãn).
4. Hệ thống tạo mới phụ lục.

### Cập nhật dữ liệu
1. Chọn hợp đồng có Trạng thái không thuộc [Đang chạy, Đã hết hạn].
2. Nhấn nút Update Data.
3. Hệ thống cập nhật thông tin hợp đồng.

### Xem và quản lý thông tin liên quan
1. Nhấn nút Xem hợp đồng gốc để xem Hợp đồng gốc (không Hợp đồng ban đầu hoặc Hợp đồng gốc có phải là mẫu hợp đồng không?).
2. Nhấn nút Xem đánh giá để xem đánh giá (không Nhân viên hoặc Số hợp đồng đề xuất là 0).
3. Nhấn nút Xem đề xuất để xem đề xuất lương (Số đề xuất lương là 0).
4. Nhấn nút Generate Offer để tạo đề xuất lương (không Nhân viên).
5. Nhấn nút Danh sách nghỉ phép để xem danh sách nghỉ phép (không Phân bổ).
6. Nhấn nút Xem kế hoạch tăng ca để xem kế hoạch tăng ca.
7. Nhấn nút Xem phiếu lương để xem phiếu lương.
8. Nhấn nút View Registers để xem sổ đăng ký.
9. Nhấn nút Click to generate missing Payroll Contribution Registers from Contract Information để tạo sổ đóng góp lương còn thiếu (không Kiểu đóng góp từ lương).
10. Nhấn nút Danh sách phụ lục để mở danh sách phụ lục (theo điều kiện trên màn hình).
11. Nhấn nút Xem yêu cầu ký để xem yêu cầu ký (Số yêu cầu ký là 0).

## Kịch bản minh họa

Mức tin cậy: [Code]

### Tạo phụ lục hợp đồng từ hợp đồng hiện tại

Kịch bản này mô tả việc tạo một phụ lục mới dựa trên hợp đồng gần nhất của nhân viên khi hợp đồng hiện tại đã có nhân viên liên kết.

Các bước thực hiện:
1. Người dùng chọn hợp đồng và nhấn nút Tạo phụ lục.
2. Hệ thống kiểm tra hợp đồng liên kết với nhân viên.
3. Hệ thống xác định hợp đồng gần nhất của nhân viên và kiểm tra tính hợp lệ:
   - Hợp đồng gần nhất phải là phụ lục.
   - Hợp đồng gần nhất phải có hợp đồng cha là phụ lục hiện tại.
4. Nếu không thỏa mãn, hệ thống báo lỗi: "A valid contract could not be found as the basis for the appendix."
5. Nếu hợp đồng hợp lệ, hệ thống lấy các giá trị mặc định từ hợp đồng gần nhất và sao chép để tạo phụ lục mới.
6. Hệ thống sinh ra bản ghi Hợp đồng mới ở trạng thái Mới.

Dữ liệu hệ thống tự điền:
- Các giá trị mặc định được lấy từ hợp đồng gần nhất để chuẩn bị cho phụ lục mới.

Chứng từ và bút toán:
- Chứng từ được sinh: Hợp đồng mới.
- Bút toán Nợ/Có: Theo trường cấu hình.

> **Lưu ý:** Nếu hợp đồng được tạo từ một hợp đồng khác, hệ thống yêu cầu người dùng truy cập vào hợp đồng đó để tạo phụ lục.

### Tạo Đăng ký Đóng góp từ Lương còn thiếu

Kịch bản này mô tả việc hệ thống tự động rà soát và tạo các bản ghi đóng góp còn thiếu dựa trên cấu hình của hợp đồng khi trường Kiểu đóng góp từ lương chưa được chọn.

Các bước thực hiện:
1. Người dùng chọn hợp đồng và nhấn nút Click to generate missing Payroll Contribution Registers from Contract Information.
2. Hệ thống xác định phạm vi của hợp đồng và duyệt qua các bản ghi hợp đồng có thiết lập Kiểu đóng góp từ lương.
3. Hệ thống kiểm tra các kiểu đóng góp hiện có và xác định các kiểu đóng góp chưa có trong danh sách đăng ký hiện tại.
4. Hệ thống tạo mới các bản ghi Đăng ký Đóng góp từ Lương cho các kiểu đóng góp còn thiếu ở trạng thái Mới.
5. Hệ thống cập nhật các bản ghi mới vào danh sách Đăng ký Đóng góp từ Lương của hợp đồng.
6. Hệ thống tính toán lại số tiền đóng góp dựa trên loại đóng góp.
7. Nếu số tiền đóng góp tính toán khác với cơ sở đóng góp hiện tại, hệ thống thực hiện thay đổi cơ sở đóng góp và cập nhật ngày thay đổi là ngày bắt đầu hợp đồng.
8. Hệ thống xác nhận tất cả các bản ghi Đăng ký Đóng góp từ Lương đang ở trạng thái Mới.

Dữ liệu hệ thống tự điền:
- Đăng ký Đóng góp từ Lương lấy từ các kiểu đóng góp được chọn trên hợp đồng.

Chứng từ và bút toán:
- Chứng từ được sinh: Đăng ký Đóng góp từ Lương mới ở trạng thái Mới.
- Bút toán Nợ/Có: Theo trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (101 trường); 6 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên hợp đồng | Contract Reference | Dùng để đặt tên cho hợp đồng. | Chuẩn bị ghi đè |
| Đang hoạt động | Active | Dùng để xác định hợp đồng có đang hoạt động hay không. | Chuẩn Odoo |
| Loại cấu trúc lương | Salary Structure Type | Dùng để chọn loại cấu trúc lương. | Chuẩn bị ghi đè |
| Nhân viên | Employee | Dùng để chọn nhân viên thuộc hợp đồng. | Chuẩn bị ghi đè |
| Bộ phận | Department | Dùng để chọn bộ phận làm việc. | Chuẩn Odoo |
| Chức vụ | Job Position | Dùng để chọn chức vụ của nhân viên. | Chuẩn bị ghi đè |
| Ngày bắt đầu | Contract Start Date | Dùng để ghi nhận ngày bắt đầu hợp đồng. | Chuẩn bị ghi đè |
| Ngày kết thúc | Actual Termination Date | Dùng để ghi nhận ngày kết thúc thực tế. | Chuẩn bị ghi đè |
| Kết thúc Thử việc | End of Trial Period | Dùng để ghi nhận ngày kết thúc thời gian thử việc. | Chuẩn bị ghi đè |
| Thời gian làm việc | Working Schedule | Dùng để chọn lịch làm việc của nhân viên. | Chuẩn bị ghi đè |
| Lương cơ bản | Basic Wage | Dùng để ghi nhận mức lương cơ bản. | Chuẩn bị ghi đè |
| Mức lương hợp đồng | Contract Wage | Dùng để ghi nhận mức lương trên hợp đồng. | Chuẩn Odoo |
| Ghi chú | Notes | Dùng để ghi chú thông tin bổ sung. | Chuẩn Odoo |
| Trạng thái | Status | Dùng để quản lý trạng thái hợp đồng. | Chuẩn Odoo |
| Công ty | Company Id | Dùng để chọn công ty chủ quản. | Chuẩn Odoo |
| Quốc gia công ty | Company country | Dùng để chọn quốc gia của công ty. | Chuẩn Odoo |
| Mã Quốc gia | Country Code | Dùng để ghi nhận mã quốc gia. | Chuẩn Odoo |
| Kiểu Hợp đồng | Contract Type | Dùng để chọn loại hợp đồng. | Chuẩn bị ghi đè |
| Số lượng hợp đồng | Contracts Count | Dùng để ghi nhận số lượng hợp đồng. | Chuẩn Odoo |
| Trạng thái kanban | Kanban State | Dùng để quản lý trạng thái trên giao diện Kanban. | Chuẩn Odoo |
| Tiền tệ | Currency | Dùng để chọn loại tiền tệ. | Chuẩn Odoo |
| Chịu trách nhiệm | HR Responsible | Dùng để chọn người chịu trách nhiệm phê duyệt. | Chuẩn Odoo |
| Lịch không khớp | Calendar Mismatch | Dùng để báo hiệu lịch làm việc không khớp. | Chuẩn Odoo |
| Chế độ chấm công | Work Entry Source | Dùng để chọn nguồn tạo dữ liệu chấm công. | Chuẩn bị ghi đè |
| Mã | Code | Dùng để đặt mã định danh cho hợp đồng. | Tùy chỉnh Xboss |
| Địa chỉ liên hệ | Work Address | Dùng để chọn địa chỉ liên hệ. | Tùy chỉnh Xboss |
| Chế độ | Mode | Dùng để chọn chế độ hoạt động. | Tùy chỉnh Xboss |
| Ngày kết thúc hợp đồng | Contract End Date | Dùng để ghi nhận ngày kết thúc hợp đồng cố định. | Tùy chỉnh Xboss |
| Số lần ký | Number Of Times Contract | Dùng để ghi nhận số lần ký kết hợp đồng. | Tùy chỉnh Xboss |
| Ngày ký | Signed Date | Dùng để ghi nhận ngày ký kết hợp đồng. | Tùy chỉnh Xboss |
| Ký tên | Signed By | Dùng để chọn người ký tên. | Tùy chỉnh Xboss |
| Chữ ký được yêu cầu | Requested Signatures | Dùng để quản lý các yêu cầu ký kết. | Tùy chỉnh Xboss |
| Số yêu cầu ký | Sign Request Count | Dùng để ghi nhận số lượng yêu cầu ký. | Tùy chỉnh Xboss |
| Accepted Shift Rotation | Accepted Shift Rotation | Dùng để xác nhận việc xoay vòng ca. | Tùy chỉnh Xboss |
| Shift Rotation Rule | Shift Rotation Rule | Dùng để chọn quy tắc xoay vòng ca. | Tùy chỉnh Xboss |
| Begin Rule Line | Begin Rule Line | Dùng để chọn quy tắc bắt đầu xoay vòng. | Tùy chỉnh Xboss |
| Shift Schedule | Shift Schedule | Dùng để quản lý lịch trình xoay vòng ca. | Tùy chỉnh Xboss |
| Hợp đồng ban đầu | Origin Contract | Dùng để chọn hợp đồng gốc làm mẫu. | Tùy chỉnh Xboss |
| Hợp đồng gốc có phải là mẫu hợp đồng không? | Is origin contract a contract template? | Dùng để xác định hợp đồng gốc là mẫu. | Tùy chỉnh Xboss |
| Được tạo từ mã token | Created From Token | Dùng để ghi nhận mã token bảo mật. | Tùy chỉnh Xboss |
| Ứng viên | Applicant Id | Chọn ứng viên cho hợp đồng. | Tùy chỉnh Xboss |
| Số hợp đồng đề xuất | Proposed Contracts Count | Số lượng hợp đồng được đề xuất. | Tùy chỉnh Xboss |
| Hợp đồng mẫu | Contract Template | Chọn hợp đồng mẫu để sử dụng khi đưa ra đề xuất. | Tùy chỉnh Xboss |
| Mẫu tài liệu hợp đồng mới | New Contract Document Template | Chọn mẫu tài liệu để ứng viên ký chấp nhận đề xuất hợp đồng. | Tùy chỉnh Xboss |
| Mẫu tài liệu cập nhật hợp đồng | Contract Update Document Template | Default document that the employee will have to sign to update his contract. | Tùy chỉnh Xboss |
| # Chữ ký | # Signatures | Số lượng chữ ký trên hợp đồng. | Tùy chỉnh Xboss |
| Tên tệp Image 1920 | Image 1920 Filename | Tên tệp hình ảnh. | Tùy chỉnh Xboss |
| Hình ảnh | Image 1920 | Hình ảnh minh họa. | Tùy chỉnh Xboss |
| Nghỉ phép thêm | Extra Time Off | Số ngày nghỉ phép hưởng lương mỗi năm. | Tùy chỉnh Xboss |
| Lương kèm ngày lễ | Wage with Holidays | Mức lương bao gồm cả ngày nghỉ lễ. | Tùy chỉnh Xboss |
| Lương chính thức | Wage on Payroll | Mức lương chính thức khi ký hợp đồng. | Tùy chỉnh Xboss |
| Đề xuất lương | Salary Offer Ids | Danh sách các đề xuất lương. | Tùy chỉnh Xboss |
| Số đề xuất lương | Salary Offers Count | Số lượng đề xuất lương. | Tùy chỉnh Xboss |
| Chi phí hàng năm (Thực tế) | Yearly Cost (Real) | Tổng chi phí thực tế hàng năm cho nhân viên. | Tùy chỉnh Xboss |
| Chi phí hàng tháng (Thực tế) | Monthly Cost (Real) | Tổng chi phí hàng tháng cho nhân viên. | Tùy chỉnh Xboss |
| Tuổi hợp đồng bằng năm | Contract Age in years | Số năm của hợp đồng. | Tùy chỉnh Xboss |
| Tuổi hợp đồng bằng tháng | Contract Age in months | Số tháng của hợp đồng. | Tùy chỉnh Xboss |
| Tuổi hợp đồng | Contract Age | Hiển thị thời hạn hợp đồng bằng chữ. | Tùy chỉnh Xboss |
| Phân bổ | Allocation | Chọn cách phân bổ nghỉ phép. | Tùy chỉnh Xboss |
| Chế độ Nhận diện Giờ tăng ca | Overtime Recognition Mode | Chọn cách xác định giờ tăng ca thực tế. | Tùy chỉnh Xboss |
| Dòng Kế hoạch Tăng ca | Overtime Plan Lines | Danh sách các dòng kế hoạch tăng ca. | Tùy chỉnh Xboss |
| SL Kế hoạch tăng ca | Overtime Plans Count | Số lượng kế hoạch tăng ca. | Tùy chỉnh Xboss |
| Chế độ tiền cơ sở tính tăng ca | Overtime Base Mode | Chọn cách tính tiền cơ sở cho tăng ca. | Tùy chỉnh Xboss |
| Tiền tính tăng ca | Overtime Base Amount | Số tiền cơ sở hàng tháng dùng để tính tăng ca. | Tùy chỉnh Xboss |
| Cấu trúc lương | Salary Structure | Chọn cấu trúc lương cho hợp đồng. | Tùy chỉnh Xboss |
| Cấu trúc Lương tháng 13 | 13th-Month Salary Structure | Chọn cấu trúc lương cho lương tháng 13. | Tùy chỉnh Xboss |
| Phúc lợi hàng tháng | Monthly Advantages | Danh sách các phúc lợi hàng tháng. | Tùy chỉnh Xboss |
| Lương tổng | Gross Salary | Mức lương tổng của nhân viên. | Tùy chỉnh Xboss |
| Tổng phụ cấp | Total Advantages | Tổng số tiền phụ cấp. | Tùy chỉnh Xboss |
| Kiểu đóng góp từ lương | Payroll Contribution Types | Chọn các loại đóng góp từ lương. | Tùy chỉnh Xboss |
| Đăng ký Đóng góp từ Lương | Payroll Contribution Registers | Danh sách đăng ký đóng góp từ lương. | Tùy chỉnh Xboss |
| Chính sách thuế TNCN | Personal Tax Policy | Chọn chính sách thuế thu nhập cá nhân. | Tùy chỉnh Xboss |
| Quy tắc thuế | Tax Rule | Chọn quy tắc thuế thu nhập cá nhân. | Tùy chỉnh Xboss |
| Phiếu lương | Payslip Ids | Danh sách các phiếu lương liên quan. | Tùy chỉnh Xboss |
| Số lượng phiếu lương | Payslips Count | Số lượng phiếu lương đã tạo. | Tùy chỉnh Xboss |
| Chế độ tính lương | Salary Computation Mode | Chọn cách tính lương theo ngày hoặc giờ. | Tùy chỉnh Xboss |
| Tự động Tạo Phiếu lương | Payslips Auto-Generation | Tự động tạo phiếu lương cho hợp đồng. | Tùy chỉnh Xboss |
| Phê duyệt Chấm công | Timesheet Approval | Yêu cầu phê duyệt cho dữ liệu chấm công. | Tùy chỉnh Xboss |
| Áp dụng phân ca cho vào/ra | Enable Planning for Attendance | Áp dụng lịch làm việc cho việc chấm công. | Tùy chỉnh Xboss |
| Is an Appendix | Is an Appendix | Đánh dấu hợp đồng là phụ lục. | Tùy chỉnh Xboss |
| Parent Contract | Parent Contract | Chọn hợp đồng chính nếu đây là phụ lục. | Tùy chỉnh Xboss |
| Base Contract | Base Contract | Chọn hợp đồng làm cơ sở cho phụ lục này. | Tùy chỉnh Xboss |
| Appendices | Appendices | Danh sách các phụ lục thuộc hợp đồng chính. | Tùy chỉnh Xboss |
| Appendix Count | Appendix Count | - | Tùy chỉnh Xboss |
| Former Wage | Former Wage | Lương từ hợp đồng hoặc thỏa thuận trước đó. | Tùy chỉnh Xboss |
| Phân bổ nghỉ phép | Leave Allocation | - | Tùy chỉnh Xboss |
| Cấp nghỉ phép năm | Annual Leave Pay | - | Tùy chỉnh Xboss |
| Tài khoản Chi phí | Expense Account | Tài khoản chi phí mặc định cho chi phí nhân viên. | Tùy chỉnh Xboss |
| Sổ nhật ký Lương | Salary Journal | - | Tùy chỉnh Xboss |
| Vùng hành chính | Administrative Region | Chọn vùng hành chính của nhân viên. | Tùy chỉnh Xboss |
| Đóng góp lương theo vùng hành chính | Administrative Region Payroll Contributions | - | Tùy chỉnh Xboss |
| Đặt giá suất ăn | Set Meal Price | Kích hoạt thiết lập giá suất ăn. | Tùy chỉnh Xboss |
| Trả tiền cho mỗi suất ăn | Pay Per Meal | Số tiền nhân viên phải trả cho mỗi suất ăn. | Tùy chỉnh Xboss |
| Kích hoạt Bảng chấm công tính lương | Payroll Timesheet Enabled | Kích hoạt tính lương dựa trên bảng chấm công. | Tùy chỉnh Xboss |
| Cấp bậc | Job Level | - | Tùy chỉnh Xboss |
| Email | Email | Địa chỉ email công việc. | Tùy chỉnh Xboss |
| Phân loại | Job Type | - | Tùy chỉnh Xboss |
| Phần trăm thử việc | Probation Salary Percentage | Phần trăm lương trong giai đoạn thử việc. | Tùy chỉnh Xboss |
| Nhận kết quả trước | Days before receive result | - | Tùy chỉnh Xboss |
| Người kí được ủy quyền | Authorized Signer | - | Tùy chỉnh Xboss |
| Link điền thông tin ứng viên | Is From Applicant | Xác định thông tin từ hồ sơ ứng viên. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên hợp đồng | Tự tính | tự tính từ Kiểu Hợp đồng, Nhân viên (có lưu) | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình hoặc theo điều kiện trên màn hình |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Loại cấu trúc lương | Tự tính | mặc định tính lúc tạo mới [Code]; tự tính từ Công ty, Công ty, Chức vụ (có lưu) | Luôn bắt buộc | Khóa khi Trạng thái khác Mới |
| Nhân viên | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc Trạng thái khác Mới |
| Bộ phận | Tự tính | tự tính từ Nhân viên, Loại cấu trúc lương, Nhân viên (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc Trạng thái khác Mới |
| Chức vụ | Tự tính | tự tính từ Nhân viên, Loại cấu trúc lương, Nhân viên (có lưu) | - | Khóa khi Trạng thái khác Mới |
| Ngày bắt đầu | Người dùng nhập | mặc định fields.Date.today | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình hoặc Trạng thái khác Mới |
| Ngày kết thúc | Người dùng nhập | điền khi đổi Ngày kết thúc hợp đồng; điền khi đổi Ngày bắt đầu, Kiểu Hợp đồng | - | Khóa khi luôn khóa trên một số màn hình hoặc Trạng thái là Đã hủy |
| Kết thúc Thử việc | Tự tính | điền khi đổi Kiểu Hợp đồng; tự tính từ Kiểu Hợp đồng, Ngày kết thúc, Ngày kết thúc hợp đồng (có lưu) | - | Khóa khi Trạng thái khác Mới |
| Thời gian làm việc | Tự tính | mặc định tính lúc tạo mới [Code]; điền khi đổi Loại cấu trúc lương; tự tính từ Nhân viên, Loại cấu trúc lương, Nhân viên (có lưu) | Luôn bắt buộc trên màn hình | Khóa khi Trạng thái khác Mới |
| Lương cơ bản | Tự tính | điền khi đổi Chi phí hàng năm (Thực tế); điền khi đổi Lương chính thức, Phần trăm thử việc; tự tính từ Chức vụ (có lưu) | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình hoặc Trạng thái khác Mới |
| Mức lương hợp đồng | Tự tính | tự tính từ Lương cơ bản, Lương cơ bản, Lương chính thức | - | Luôn sửa được |
| Ghi chú | Người dùng nhập | - | - | Khóa khi Trạng thái khác Mới |
| Trạng thái | Người dùng nhập | mặc định Mới | - | Luôn sửa được |
| Công ty | Tự tính | mặc định tính lúc tạo mới [Code]; tự tính từ Nhân viên, Loại cấu trúc lương, Nhân viên (có lưu) | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Quốc gia công ty | Tự lấy | lấy từ Công ty | - | Không sửa tay (tự tính hoặc tự lấy) |
| Mã Quốc gia | Tự lấy | lấy từ Quốc gia công ty | - | Không sửa tay (tự tính hoặc tự lấy) |
| Kiểu Hợp đồng | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Trạng thái khác Mới |
| Số lượng hợp đồng | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Trạng thái kanban | Người dùng nhập | mặc định Xám | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Tiền tệ | Tự lấy | lấy từ Công ty | - | Không sửa tay (tự tính hoặc tự lấy) |
| Chịu trách nhiệm | Người dùng nhập | điền khi đổi Hợp đồng mẫu | Luôn bắt buộc trên màn hình | Khóa khi Trạng thái khác Mới |
| Lịch không khớp | Tự tính | tự tính từ Thời gian làm việc | - | Luôn sửa được |
| Chế độ chấm công | Người dùng nhập | mặc định attendance | Luôn bắt buộc | Khóa khi Trạng thái khác Mới |
| Mã | Người dùng nhập | mặc định tính lúc tạo mới [Code]; gán thêm khi lưu mới | - | Khóa khi Nhân viên khác sai |
| Địa chỉ liên hệ | Tự tính | tự tính từ Công ty (có lưu) | Luôn bắt buộc | Khóa khi Trạng thái khác Mới |
| Chế độ | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Trạng thái khác Mới |
| Ngày kết thúc hợp đồng | Người dùng nhập | điền khi đổi Ngày bắt đầu, Kiểu Hợp đồng | - | Khóa khi luôn khóa trên một số màn hình hoặc Trạng thái khác Mới |
| Số lần ký | Người dùng nhập | mặc định 1 | - | Khóa khi Trạng thái khác Mới |
| Ngày ký | Tự tính | tự tính từ Ngày bắt đầu (có lưu) | - | Khóa khi Trạng thái khác Mới |
| Ký tên | Người dùng nhập | - | - | Khóa khi Trạng thái khác Mới |
| Chữ ký được yêu cầu | Người dùng nhập | - | - | Luôn sửa được |
| Số yêu cầu ký | Tự tính | tự tính từ Chữ ký được yêu cầu | - | Luôn sửa được |
| Accepted Shift Rotation | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Shift Rotation Rule | Người dùng nhập | - | Khi Accepted Shift Rotation là đúng | Luôn sửa được |
| Begin Rule Line | Người dùng nhập | - | Khi Accepted Shift Rotation là đúng | Luôn sửa được |
| Shift Schedule | Người dùng nhập | - | - | Luôn sửa được |
| Hợp đồng ban đầu | Người dùng nhập | - | - | Luôn sửa được |
| Hợp đồng gốc có phải là mẫu hợp đồng không? | Tự tính | tự tính từ Hợp đồng ban đầu | - | Không sửa tay (tự tính hoặc tự lấy) |
| Được tạo từ mã token | Người dùng nhập | - | - | Luôn sửa được |
| Ứng viên | Người dùng nhập | - | - | Luôn sửa được |
| Số hợp đồng đề xuất | Tự tính | tự tính từ Hợp đồng ban đầu | - | Luôn sửa được |
| Hợp đồng mẫu | Tự tính | tự tính từ Chức vụ (có lưu) | - | Luôn sửa được |
| Mẫu tài liệu hợp đồng mới | Tự tính | tự tính từ Hợp đồng mẫu (có lưu) | - | Luôn sửa được |
| Mẫu tài liệu cập nhật hợp đồng | Tự tính | tự tính từ Hợp đồng mẫu (có lưu) | - | Luôn sửa được |
| # Chữ ký | Tự tính | tự tính | - | Luôn sửa được |
| Tên tệp Image 1920 | Người dùng nhập | - | - | Luôn sửa được |
| Hình ảnh | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Nghỉ phép thêm | Người dùng nhập | - | - | Luôn sửa được |
| Lương kèm ngày lễ | Tự tính | tự tính từ Nghỉ phép thêm, Lương cơ bản, Chi phí hàng năm (Thực tế) | - | Luôn sửa được |
| Lương chính thức | Người dùng nhập | - | - | Khóa khi Trạng thái khác Mới |
| Đề xuất lương | Người dùng nhập | - | - | Luôn sửa được |
| Số đề xuất lương | Tự tính | tự tính | - | Luôn sửa được |
| Chi phí hàng năm (Thực tế) | Tự tính | điền khi đổi Chi phí hàng năm (Thực tế); tự tính (có lưu) | - | Luôn sửa được |
| Chi phí hàng tháng (Thực tế) | Tự tính | tự tính từ Chi phí hàng năm (Thực tế) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tuổi hợp đồng bằng năm | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc | - | Luôn sửa được |
| Tuổi hợp đồng bằng tháng | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc | - | Luôn sửa được |
| Tuổi hợp đồng | Tự tính | tự tính từ Ngày bắt đầu, Ngày kết thúc | - | Luôn sửa được |
| Phân bổ | Hệ thống điền | - | - | Không sửa tay |
| Chế độ Nhận diện Giờ tăng ca | Người dùng nhập | mặc định False | - | Khóa khi Trạng thái khác Mới |
| Dòng Kế hoạch Tăng ca | Người dùng nhập | - | - | Luôn sửa được |
| SL Kế hoạch tăng ca | Tự tính | tự tính | - | Luôn sửa được |
| Chế độ tiền cơ sở tính tăng ca | Người dùng nhập | mặc định Lương cơ bản cộng chế độ phúc lợi theo cấu hình | Luôn bắt buộc | Khóa khi Trạng thái khác Mới |
| Tiền tính tăng ca | Tự tính | tự tính từ Chế độ tiền cơ sở tính tăng ca, Lương cơ bản, Phúc lợi hàng tháng, Lương tổng (có lưu) | Khi Chế độ tiền cơ sở tính tăng ca là Nhập thủ công | Khóa khi Chế độ tiền cơ sở tính tăng ca khác Nhập thủ công |
| Cấu trúc lương | Tự tính | tự tính từ Loại cấu trúc lương (có lưu) | Luôn bắt buộc trên màn hình | Khóa khi Trạng thái khác Mới |
| Cấu trúc Lương tháng 13 | Tự tính | tự tính từ Loại cấu trúc lương (có lưu) | - | Luôn sửa được |
| Phúc lợi hàng tháng | Người dùng nhập | - | - | Khóa khi Trạng thái khác Mới |
| Lương tổng | Tự tính | tự tính từ Lương cơ bản, Phúc lợi hàng tháng, Lương cơ bản, Tổng phụ cấp (có lưu) | - | Luôn sửa được |
| Tổng phụ cấp | Tự tính | tự tính từ Phúc lợi hàng tháng, Phúc lợi hàng tháng (có lưu) | - | Luôn sửa được |
| Kiểu đóng góp từ lương | Tự tính | tự tính từ Kiểu Hợp đồng (có lưu) | - | Khóa khi Trạng thái khác Mới |
| Đăng ký Đóng góp từ Lương | Tự tính | tự tính từ Nhân viên, Kiểu đóng góp từ lương (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Chính sách thuế TNCN | Tự tính | mặc định escalation; tự điền lúc tạo mới; tự tính từ Kiểu Hợp đồng (có lưu) | Luôn bắt buộc | Khóa khi Trạng thái khác Mới |
| Quy tắc thuế | Tự tính | tự tính từ Chính sách thuế TNCN, Công ty, Kiểu Hợp đồng (có lưu) | Luôn bắt buộc trên màn hình | Khóa khi Trạng thái khác Mới |
| Phiếu lương | Người dùng nhập | - | - | Luôn sửa được |
| Số lượng phiếu lương | Tự tính | tự tính | - | Luôn sửa được |
| Chế độ tính lương | Tự tính | mặc định Cơ sở Ngày; tự tính từ Kiểu Hợp đồng (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Tự động Tạo Phiếu lương | Tự tính | tự tính từ Công ty (có lưu) | - | Khóa khi Trạng thái khác Mới |
| Phê duyệt Chấm công | Tự tính | tự tính từ Bộ phận, Chức vụ (có lưu) | - | Luôn sửa được |
| Áp dụng phân ca cho vào/ra | Tự tính | tự tính từ Thời gian làm việc, Chế độ chấm công (có lưu) | - | Khóa khi Trạng thái khác Mới |
| Is an Appendix | Người dùng nhập | mặc định theo màn hình hoặc nút mở chứng từ | - | Luôn sửa được |
| Parent Contract | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Base Contract | Người dùng nhập | - | - | Luôn sửa được |
| Appendices | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Appendix Count | Tự tính | tự tính từ Appendices | - | Luôn sửa được |
| Former Wage | Hệ thống điền | - | - | Không sửa tay |
| Phân bổ nghỉ phép | Người dùng nhập | - | - | Luôn sửa được |
| Cấp nghỉ phép năm | Tự tính | tự tính từ Kiểu Hợp đồng (có lưu) | - | Khóa khi Trạng thái là Đang chạy |
| Tài khoản Chi phí | Người dùng nhập | - | - | Khóa khi Trạng thái khác Mới |
| Sổ nhật ký Lương | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Khóa khi Trạng thái khác Mới |
| Vùng hành chính | Tự tính | tự tính từ Nhân viên (có lưu) | - | Khóa khi Trạng thái khác Mới |
| Đóng góp lương theo vùng hành chính | Tự tính | tự tính từ Vùng hành chính, Kiểu đóng góp từ lương | - | Luôn sửa được |
| Đặt giá suất ăn | Người dùng nhập | - | - | Luôn sửa được |
| Trả tiền cho mỗi suất ăn | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Kích hoạt Bảng chấm công tính lương | Tự tính | mặc định False; tự tính từ Chức vụ (có lưu) | - | Luôn sửa được |
| Cấp bậc | Tự tính | tự tính từ Nhân viên, Loại cấu trúc lương, Nhân viên (có lưu) | - | Khóa khi Trạng thái khác Mới |
| Email | Tự lấy | lấy từ Nhân viên | - | Luôn sửa được |
| Phân loại | Tự lấy | lấy từ Kiểu Hợp đồng | - | Luôn sửa được |
| Phần trăm thử việc | Người dùng nhập | - | - | Khóa khi Trạng thái khác Mới |
| Nhận kết quả trước | Tự tính | tự tính | - | Luôn sửa được |
| Người kí được ủy quyền | Người dùng nhập | - | - | Luôn sửa được |
| Link điền thông tin ứng viên | Tự tính | tự tính từ Ứng viên (có lưu) | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Mới | - |
| Đang chạy | - |
| Đã hết hạn | - |
| Đã hủy | - |

Giá trị của Trạng thái kanban:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Xám | - |
| Xanh lá | - |
| Đỏ | - |

Giá trị của Chế độ chấm công:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Thời gian làm việc | - |
| Phân ca | - |

Giá trị của Chế độ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Mới | - |
| Làm mới | - |
| Decrease | - |
| Increase | - |
| Other | - |

Giá trị của Chế độ Nhận diện Giờ tăng ca:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Có mặt hoặc Có chấm công | - |
| Có mặt và Có chấm công | - |

Giá trị của Chế độ tiền cơ sở tính tăng ca:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nhập thủ công | - |
| Lương Cơ bản | - |
| Lương Tổng | - |
| Lương cơ bản cộng chế độ phúc lợi theo cấu hình | - |

Giá trị của Chế độ tính lương:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Cơ sở Giờ | - |
| Cơ sở Ngày | - |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Loại cấu trúc lương: mặc định tính lúc tạo mới [Code]; tự tính từ Công ty, Công ty, Chức vụ (có lưu)
- Ngày bắt đầu: mặc định fields.Date.today
- Thời gian làm việc: mặc định tính lúc tạo mới [Code]; điền khi đổi Loại cấu trúc lương; tự tính từ Nhân viên, Loại cấu trúc lương, Nhân viên (có lưu)
- Trạng thái: mặc định Mới
- Công ty: mặc định tính lúc tạo mới [Code]; tự tính từ Nhân viên, Loại cấu trúc lương, Nhân viên (có lưu)
- Kiểu Hợp đồng: mặc định tính lúc tạo mới [Code]
- Trạng thái kanban: mặc định Xám
- Tạo từ: mặc định tính lúc tạo mới [Code]
- Tạo đến: mặc định tính lúc tạo mới [Code]
- Chế độ chấm công: mặc định attendance
- Mã: mặc định tính lúc tạo mới [Code]; gán thêm khi lưu mới
- Chế độ: mặc định tính lúc tạo mới [Code]
- Số lần ký: mặc định 1
- Accepted Shift Rotation: mặc định False
- Chế độ Nhận diện Giờ tăng ca: mặc định False
- Chế độ tiền cơ sở tính tăng ca: mặc định Lương cơ bản cộng chế độ phúc lợi theo cấu hình
- Chính sách thuế TNCN: mặc định escalation; tự điền lúc tạo mới; tự tính từ Kiểu Hợp đồng (có lưu)
- Chế độ tính lương: mặc định Cơ sở Ngày; tự tính từ Kiểu Hợp đồng (có lưu)
- Sổ nhật ký Lương: mặc định tính lúc tạo mới [Code]
- Trả tiền cho mỗi suất ăn: mặc định tính lúc tạo mới [Code]
- Kích hoạt Bảng chấm công tính lương: mặc định False; tự tính từ Chức vụ (có lưu)
- Is an Appendix: mặc định theo màn hình hoặc nút mở chứng từ

Khi chọn hoặc đổi trường trên form:
- Khi đổi Loại cấu trúc lương: hệ thống điền Thời gian làm việc
- Khi đổi Ngày kết thúc hợp đồng: hệ thống điền Ngày kết thúc
- Khi đổi Ngày bắt đầu, Kiểu Hợp đồng: hệ thống điền Ngày kết thúc, Ngày kết thúc hợp đồng
- Khi đổi Hợp đồng mẫu: hệ thống điền Chịu trách nhiệm
- Khi đổi Chi phí hàng năm (Thực tế): hệ thống điền Lương cơ bản
- Khi đổi Lương chính thức, Phần trăm thử việc: hệ thống điền Lương cơ bản
- Khi đổi Kiểu Hợp đồng: hệ thống điền Kết thúc Thử việc

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Loại cấu trúc lương, Thời gian làm việc, Công ty, Mã (gán thêm khi lưu mới), Chính sách thuế TNCN, Chế độ tính lương, Kích hoạt Bảng chấm công tính lương, Chi phí hàng năm (Thực tế), Lương cơ bản, Kết thúc Thử việc, Tên hợp đồng, Bộ phận, Chức vụ, Địa chỉ liên hệ, Ngày ký, Hợp đồng mẫu, Mẫu tài liệu hợp đồng mới, Mẫu tài liệu cập nhật hợp đồng, Tiền tính tăng ca, Cấu trúc lương, Cấu trúc Lương tháng 13, Lương tổng, Tổng phụ cấp, Kiểu đóng góp từ lương, Đăng ký Đóng góp từ Lương, Quy tắc thuế, Tự động Tạo Phiếu lương, Phê duyệt Chấm công, Áp dụng phân ca cho vào/ra, Cấp nghỉ phép năm, Vùng hành chính, Cấp bậc, Link điền thông tin ứng viên

Khi bấm nút:
- Contract Termination: ghi Trạng thái kanban

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| action_open_contract_list | ẩn khi Số lượng hợp đồng là 0 | hr contract manager | Chuẩn Odoo | chưa lập |
| open_sign_requests | ẩn khi Số yêu cầu ký là 0 | sign user | Tùy chỉnh Xboss | có |
| action_view_origin_contract | ẩn khi không Hợp đồng ban đầu hoặc Hợp đồng gốc có phải là mẫu hợp đồng không? | - | Tùy chỉnh Xboss | chưa lập |
| action_show_contract_reviews | ẩn khi không Nhân viên hoặc Số hợp đồng đề xuất là 0 | - | Tùy chỉnh Xboss | chưa lập |
| action_show_offers | ẩn khi Số đề xuất lương là 0 | - | Tùy chỉnh Xboss | chưa lập |
| Generate Offer | ẩn khi không Nhân viên | hr contract manager | - | có |
| action_list_leaves | ẩn khi không Phân bổ | - | Tùy chỉnh Xboss | chưa lập |
| action_view_overtime_plans | luôn hiện | overtime officer | Tùy chỉnh Xboss | chưa lập |
| action_view_payslips | luôn hiện | hr user | Tùy chỉnh Xboss | chưa lập |
| View Registers | luôn hiện | - | Tùy chỉnh Xboss | có |
| Click to generate missing Payroll Contribution Registers from Contract Information | ẩn khi không Kiểu đóng góp từ lương | - | Tùy chỉnh Xboss | có |
| Create Appendix | ẩn khi Is an Appendix | - | Tùy chỉnh Xboss | có |
| action_open_appendix_list | ẩn khi theo điều kiện trên màn hình | hr contract manager | Tùy chỉnh Xboss | chưa lập |
| Contract Renewal | ẩn khi không Ngày kết thúc hoặc (Trạng thái khác Đang chạy hoặc Trạng thái kanban khác Đỏ) và Trạng thái khác Đã hết hạn | - | Tùy chỉnh Xboss | có |
| Contract Termination | ẩn khi Trạng thái khác Đang chạy hoặc Trạng thái kanban là Xanh lá | - | Tùy chỉnh Xboss | có |
| Create Appendix | ẩn khi Trạng thái khác Đã hết hạn hoặc Is an Appendix | - | Tùy chỉnh Xboss | chưa lập |
| Update Data | ẩn khi Trạng thái không thuộc [Đang chạy, Đã hết hạn] | - | Tùy chỉnh Xboss | có |
| Create Appendix | ẩn khi Trạng thái khác Đã hết hạn hoặc Is an Appendix | - | Tùy chỉnh Xboss | chưa lập |

#### Click to generate missing Payroll Contribution Registers from Contract Information
- Kích hoạt: nút Click to generate missing Payroll Contribution Registers from Contract Information trên Hợp đồng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Kiểu đóng góp từ lương không được chọn.
- Các bước xử lý:
  1. Hệ thống tính toán lại danh sách Đăng ký Đóng góp từ Lương dựa trên phạm vi của hợp đồng.
  2. Hệ thống duyệt qua các bản ghi hợp đồng có thiết lập Kiểu đóng góp từ lương.
  3. Với mỗi bản ghi, hệ thống kiểm tra các kiểu đóng góp hiện có.
  4. Hệ thống xác định các kiểu đóng góp chưa có trong danh sách đăng ký hiện tại.
  5. Hệ thống tạo mới các bản ghi Đăng ký Đóng góp từ Lương cho các kiểu đóng góp còn thiếu ở trạng thái Mới.
  6. Hệ thống cập nhật các bản ghi mới vào danh sách Đăng ký Đóng góp từ Lương của hợp đồng.
  7. Hệ thống duyệt qua các bản ghi Đăng ký Đóng góp từ Lương hiện có của hợp đồng.
  8. Hệ thống tính toán số tiền đóng góp dựa trên loại đóng góp.
  9. Nếu số tiền đóng góp tính toán khác với cơ sở đóng góp hiện tại, hệ thống thực hiện thay đổi cơ sở đóng góp và cập nhật ngày thay đổi là ngày bắt đầu hợp đồng.
  10. Hệ thống xác nhận tất cả các bản ghi Đăng ký Đóng góp từ Lương đang ở trạng thái Mới.
- Dữ liệu tự lấy: Đăng ký Đóng góp từ Lương lấy từ các kiểu đóng góp được chọn trên hợp đồng
- Kết quả: Đăng ký Đóng góp từ Lương được tạo mới ở trạng thái Mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Create Appendix
- Kích hoạt: nút Create Appendix trên Hợp đồng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Hợp đồng phải có nhân viên liên kết. Hệ thống báo "This is not a valid contract! No employees are linked to this contract."
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu phụ lục được tạo từ một hợp đồng khác, hệ thống sẽ yêu cầu người dùng truy cập vào hợp đồng đó để tạo phụ lục.
  2. Hệ thống xác định hợp đồng gần nhất của nhân viên.
  3. Hệ thống kiểm tra tính hợp lệ của hợp đồng làm cơ sở cho phụ lục:
     - Hợp đồng gần nhất phải là phụ lục.
     - Hợp đồng gần nhất phải có hợp đồng cha là phụ lục hiện tại.
     - Nếu không thỏa mãn, hệ thống báo "A valid contract could not be found as the basis for the appendix."
  4. Hệ thống lấy các giá trị mặc định từ hợp đồng gần nhất để chuẩn bị cho phụ lục mới.
  5. Hệ thống sao chép hợp đồng gần nhất để tạo phụ lục mới.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: sinh Hợp đồng ở trạng thái Mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Yêu cầu ký trên Hợp đồng
- Ai được chạy: sign user. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Số yêu cầu ký là 0.
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu có duy nhất một yêu cầu ký thì chuyển đến xem chi tiết tài liệu đó
  2. Nếu có nhiều yêu cầu ký, hệ thống hiển thị danh sách các yêu cầu ký thuộc về hợp đồng này
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu có thông tin Nhân viên, Loại hợp đồng và Ngày bắt đầu thì thực hiện tạo mã hợp đồng dựa trên Loại hợp đồng, Ngày bắt đầu, việc là Phụ lục và thông tin Nhân viên.
  2. Hệ thống lấy mã từ chuỗi định danh của Loại hợp đồng hoặc lấy từ chuỗi định danh mặc định của Hợp đồng.
  3. Hệ thống tạo mới Hợp đồng.
  4. Hệ thống gắn thẻ cho Nhân viên nếu có mã công việc.
  5. Hệ thống xác định các bản điểm danh bị ảnh hưởng bởi các hợp đồng có trạng thái Đang chạy hoặc Đã hết hạn và thực hiện tính toán lại thời gian điểm danh hợp lệ.
  6. Hệ thống gán hợp đồng mới cho Nhân viên nếu hợp đồng có trạng thái Đang chạy hoặc có trạng thái Mới và có trạng thái Kanban là Đã hoàn thành với điều kiện số lượng hợp đồng của Nhân viên bằng 1.
  7. Hệ thống đồng bộ lịch làm việc của hợp đồng vào lịch làm việc của Nhân viên nếu hợp đồng có trạng thái Đang chạy và có thông tin Nhân viên và lịch làm việc của hợp đồng.
- Dữ liệu tự lấy: Mã hợp đồng lấy từ Loại hợp đồng, công ty lấy từ công ty hiện tại
- Kết quả: Mã hợp đồng được cập nhật; sinh Hợp đồng ở trạng thái Mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Contract Termination
- Kích hoạt: nút Contract Termination trên Hợp đồng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Hợp đồng phải có nhân viên liên kết; nhân viên phải có hợp đồng trước đó; hợp đồng hiện tại phải là hợp đồng hiện tại của nhân viên; phải có ngày kết thúc hiệu lực; loại chấm dứt cho quyết định thôi việc này phải tồn tại. Thiếu thì hệ thống báo "This is not a valid contract!\nNo employees are linked to this contract.", "Contract termination is only available when this employee already has a contract.", "You cannot terminate this contract! This is not the employee's current contract.", "Please add the effective end date for this %s.", "Termination type for this resignation decision not found."
- Các bước xử lý:
  1. Hệ thống kiểm tra các điều kiện hợp lệ của hợp đồng và nhân viên.
  2. Hệ thống cập nhật Trạng thái kanban thành Đã hết hạn.
  3. Hệ thống tìm kiếm loại phân loại có tùy chọn là offboard.
  4. Hệ thống mở cửa sổ hành động để thực hiện phân loại với các giá trị mặc định: loại phân loại, nhân viên, ngày bắt đầu là ngày hiện tại, ngày có hiệu lực là ngày sau ngày kết thúc hợp đồng, và số ngày nghỉ phép năm là 0.0.
- Dữ liệu tự lấy: không có
- Kết quả: Trạng thái kanban đổi giá trị; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Update Data
- Kích hoạt: nút Update Data trên Hợp đồng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái phải là Đang chạy hoặc Đã hết hạn. Thiếu thì hệ thống báo "Data update is only available for open or close contracts." hoặc "Data update is only available for open or close appendices."
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái hợp đồng.
  2. Hệ thống mở giao diện cập nhật dữ liệu với cửa sổ mới.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Contract Renewal
- Kích hoạt: nút Contract Renewal trên Hợp đồng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Hợp đồng phải có nhân viên liên kết; Hợp đồng phải có hợp đồng trước đó; Hợp đồng hiện tại phải là hợp đồng đang chạy; Hợp đồng trước đó phải có Ngày kết thúc; Loại hợp đồng tiếp theo phải được xác định. Hệ thống báo các thông báo sau nếu vi phạm:
  - "This is not a valid contract!\nNo employees are linked to this contract."
  - "Contract renewal is only available if you already have a prior contract."
  - "You cannot renew this contract! This is not the employee's current contract."
  - "The previous contract must be a fixed-term contract."
  - "Unable to determine the type of for this renewal contract."
- Các bước xử lý:
  1. Xác định loại hợp đồng mới dựa trên loại hợp đồng hiện tại.
  2. Xác định tên loại hợp đồng (Hợp đồng lao động hoặc Hợp đồng thử việc).
  3. Xác định Ngày bắt đầu là ngày sau Ngày kết thúc của hợp đồng hiện tại.
  4. Xác định Ngày kết thúc dựa trên thời hạn của loại hợp đồng mới.
  5. Xác định số lần ký hợp đồng dựa trên việc hợp đồng hiện tại có phải là phụ lục hay không.
  6. Tạo hợp đồng mới với trạng thái Mới, mã New và tên theo định dạng quy định.
- Dữ liệu tự lấy: Ngày bắt đầu lấy từ Ngày kết thúc của hợp đồng hiện tại cộng thêm 1 ngày; Số lần ký hợp đồng lấy từ số lần ký hợp đồng của hợp đồng hiện tại hoặc hợp đồng cha.
- Kết quả: sinh Hợp đồng ở trạng thái Mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### View Registers
- Kích hoạt: nút View Registers trên Hợp đồng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hiển thị danh sách đăng ký đóng góp của nhân viên thuộc hợp đồng này.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Create Appendix, action_list_leaves, action_open_appendix_list, action_open_contract_list, action_show_contract_reviews, action_show_offers, action_view_origin_contract, action_view_overtime_plans, action_view_payslips.

## Công thức tính

không có

## Wizard

Trình soạn thảo email
Mở từ nút: Send
Cần chọn bản ghi trước: Chưa xác định [?]
Các trường nhập và mặc định:
- Tiêu đề: Luôn bắt buộc trên màn hình; mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Thông báo chính, Record Name (có lưu)
- Nội dung: mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu)
- Thông báo chính: mặc định -
- Sử dụng mẫu: mặc định theo màn hình hoặc nút mở chứng từ
- Tệp đính kèm: mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu)
- Bố cục email thông báo: mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Sử dụng mẫu (có lưu)
- Từ: mặc định tự tính từ Chế độ soạn thảo, Từ, Mô hình tài liệu liên quan, Miền hiệu lực (có lưu)
- Tác giả: mặc định tự tính từ Chế độ soạn thảo, Từ, Mô hình tài liệu liên quan, Miền hiệu lực (có lưu)
- Chế độ soạn thảo: mặc định Đưa vào tài liệu; mặc định theo màn hình hoặc nút mở chứng từ
- Soạn thảo theo lô: mặc định tự tính từ Miền hiệu lực, ID tài liệu liên quan
- Mô hình tài liệu liên quan: mặc định tự tính từ Chế độ soạn thảo, Thông báo chính (có lưu)
- Đã bật luồng: mặc định tự tính từ Mô hình tài liệu liên quan
- ID tài liệu liên quan: mặc định tự tính từ Chế độ soạn thảo, Thông báo chính (có lưu)
- Miền hiệu lực: mặc định -
- Người phụ trách: mặc định -
- Tên miền bí danh: mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu)
- Công ty: mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu)
- Record Name: mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Thông báo chính, Miền hiệu lực (có lưu)
- Kiểu phụ: mặc định tự tính từ Chế độ soạn thảo (có lưu)
- Là một nhật ký: mặc định tự tính từ Kiểu phụ
- Trả lời Đến: Bắt buộc khi Trả lời khác Lưu trữ email và email trả lời trong cửa sổ trò chuyện của từng bản ghi và Chế độ soạn thảo là Email Gửi thư hàng loạt; mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Miền hiệu lực, ID tài liệu liên quan (có lưu)
- Cân nhắc tạo câu trả lời thành luồng mới: mặc định theo màn hình hoặc nút mở chứng từ; tự tính từ Mô hình tài liệu liên quan (có lưu)
- Trả lời: mặc định tự tính từ Cân nhắc tạo câu trả lời thành luồng mới
- Các liên hệ bổ sung: mặc định tự tính từ Chế độ soạn thảo, Mô hình tài liệu liên quan, Thông báo chính, Miền hiệu lực (có lưu)
- Xoá email: mặc định tự tính từ Chế độ soạn thảo, Sử dụng mẫu (có lưu)
Kết quả:
- Nút Send: Hiển thị khi Là một nhật ký
- Nút Log: Hiển thị khi không Là một nhật ký
- Nút Save Template: Hiển thị theo điều kiện trên màn hình; cập nhật trường Tiêu đề
- Nút Save: Luôn hiển thị; cập nhật trường Tệp đính kèm
- Nút Cancel: Luôn hiển thị; cập nhật trường Tiêu đề
Hủy được không: Có, qua nút Cancel.
Giới hạn số bản ghi khi xử lý hàng loạt: Chưa xác định [?]

(chưa có tên Việt)
Mở từ nút: Create Appendix
Cần chọn bản ghi trước: Chưa xác định [?]
Các trường nhập và mặc định:
- Contract: Luôn bắt buộc; mặc định -
- Start Date: Luôn bắt buộc; mặc định tự tính từ Contract (có lưu)
- End Date: mặc định tự tính từ Contract (có lưu)
Kết quả:
- Nút Create Appendix: Luôn hiển thị
Hủy được không: Chưa xác định [?]
Giới hạn số bản ghi khi xử lý hàng loạt: Chưa xác định [?]

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Số lần ký | "Number Of Times Contract must be greater than 1" | [?] |
| Lưu | "You can't delete a contract linked to a signed document, archive it instead." | [?] |
| Lưu thay đổi Shift Rotation Rule, Begin Rule Line | "The 'shift rotation rule' %s has no line. Please select another one" | [?] |
| Lưu thay đổi Shift Rotation Rule, Begin Rule Line | "The 'begin rule line' has no line. Please select another one" | [?] |
| Lưu thay đổi Chịu trách nhiệm, Mẫu tài liệu hợp đồng mới | "HR Responsible %s should be a User of Sign and have a valid email address when New Contract Document Template is specified" | [?] |
| Lưu | "You cannot delete the contract %s while it is still referred by the payslip %s. It is required to delete all the related payslip first. Or, you could close/cancel the contract." | [?] |
| Lưu thay đổi Is an Appendix, Parent Contract, Nhân viên, Trạng thái | "%s must be based on an existing contract." | [?] |
| Lưu thay đổi Is an Appendix, Parent Contract, Nhân viên, Trạng thái | "The employee of %s cannot be different from the employee in %s." | [?] |
| Lưu thay đổi Is an Appendix, Parent Contract, Nhân viên, Trạng thái | "%s cannot be based on a contract that is in draft or canceled status." | [?] |
| Lưu thay đổi Is an Appendix, Parent Contract, Nhân viên, Trạng thái | "%s will not need to be based on another contract." | [?] |
| Lưu thay đổi Is an Appendix, Parent Contract, Nhân viên, Trạng thái | "%s has generated an appendix. This contract cannot be in draft or canceled status." | [?] |
| Lưu thay đổi Parent Contract, Trạng thái, Trạng thái kanban, Ngày bắt đầu | "The term of %s cannot be earlier or later than the term of %s." | [?] |
| Lưu thay đổi Parent Contract, Trạng thái, Trạng thái kanban, Ngày bắt đầu | "The end date of %s is earlier than the end date of %s." | [?] |
| Lưu thay đổi Is an Appendix, Kiểu Hợp đồng, Trạng thái, Ngày kết thúc hợp đồng | "%s is a fixed-term contract. Please add the end date for this contract." | [?] |
| Lưu thay đổi Is an Appendix, Kiểu Hợp đồng, Trạng thái, Ngày kết thúc hợp đồng | "%s must have the final effective date earlier than or equal to the contract end date." | [?] |
| Bấm nút Click to generate missing Payroll Contribution Registers from Contract Information | "Please select an employee first!" | [?] |
| Bấm nút Create Appendix | "This is not a valid contract! No employees are linked to this contract." | [?] |
| Bấm nút Create Appendix | "A valid contract could not be found as the basis for the appendix." | [?] |
| Bấm nút Contract Renewal | "This is not a valid contract! No employees are linked to this contract." | [?] |
| Bấm nút Contract Renewal | "Contract renewal is only available if you already have a prior contract." | [?] |
| Bấm nút Contract Renewal | "You cannot renew this contract! This is not the employee's current contract." | [?] |
| Bấm nút Contract Renewal | "The previous contract must be a fixed-term contract." | [?] |
| Bấm nút Contract Renewal | "Unable to determine the type of contract for this renewal contract." | [?] |
| Bấm nút Contract Termination | "This is not a valid contract! No employees are linked to this contract." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái Mới | Trạng thái Đang chạy | Trạng thái Đã hết hạn | Trạng thái Đã hủy |
| :--- | :--- | :--- | :--- | :--- |
| Tên hợp đồng | Khóa khi luôn khóa trên một số màn hình hoặc theo điều kiện trên màn hình | Khóa | Khóa | Khóa |
| Loại cấu trúc lương | Khóa | Khóa | Khóa | Khóa |
| Nhân viên | Khóa | Khóa | Khóa | Khóa |
| Bộ phận | Khóa | Khóa | Khóa | Khóa |
| Chức vụ | Khóa | Khóa | Khóa | Khóa |
| Ngày bắt đầu | Khóa | Khóa | Khóa | Khóa |
| Ngày kết thúc | Khóa | Khóa | Khóa | Khóa |
| Kết thúc Thử việc | Khóa | Khóa | Khóa | Khóa |
| Thời gian làm việc | Khóa | Khóa | Khóa | Khóa |
| Lương cơ bản | Khóa | Khóa | Khóa | Khóa |
| Ghi chú | Khóa | Khóa | Khóa | Khóa |
| Công ty | Khóa | Khóa | Khóa | Khóa |
| Quốc gia công ty | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) |
| Mã Quốc gia | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) |
| Kiểu Hợp đồng | Khóa | Khóa | Khóa | Khóa |
| Trạng thái kanban | Khóa | Khóa | Khóa | Khóa |
| Tiền tệ | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) |
| Chịu trách nhiệm | Khóa | Khóa | Khóa | Khóa |
| Chế độ chấm công | Khóa | Khóa | Khóa | Khóa |
| Mã | Khóa khi Nhân viên khác sai | Khóa | Khóa | Khóa |
| Địa chỉ liên hệ | Khóa | Khóa | Khóa | Khóa |
| Chế độ | Khóa | Khóa | Khóa | Khóa |
| Ngày kết thúc hợp đồng | Khóa | Khóa | Khóa | Khóa |
| Số lần ký | Khóa | Khóa | Khóa | Khóa |
| Ngày ký | Khóa | Khóa | Khóa | Khóa |
| Ký tên | Khóa | Khóa | Khóa | Khóa |
| Hợp đồng gốc có phải là mẫu hợp đồng không? | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) |
| Lương chính thức | Khóa | Khóa | Khóa | Khóa |
| Chi phí hàng tháng (Thực tế) | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) | Không sửa tay (tự tính hoặc tự lấy) |
| Phân bổ | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay |
| Chế độ Nhận diện Giờ tăng ca | Khóa | Khóa | Khóa | Khóa |
| Chế độ tiền cơ sở tính tăng ca | Khóa | Khóa | Khóa | Khóa |
| Tiền tính tăng ca | Khóa khi Chế độ tiền cơ sở tính tăng ca khác Nhập thủ công | Khóa | Khóa | Khóa |
| Cấu trúc lương | Khóa | Khóa | Khóa | Khóa |
| Phúc lợi hàng tháng | Khóa | Khóa | Khóa | Khóa |
| Kiểu đóng góp từ lương | Khóa | Khóa | Khóa | Khóa |
| Đăng ký Đóng góp từ Lương | Khóa | Khóa | Khóa | Khóa |
| Chính sách thuế TNCN | Khóa | Khóa | Khóa | Khóa |
| Quy tắc thuế | Khóa | Khóa | Khóa | Khóa |
| Tự động Tạo Phiếu lương | Khóa | Khóa | Khóa | Khóa |
| Áp dụng phân ca cho vào/ra | Khóa | Khóa | Khóa | Khóa |
| Parent Contract | Khóa | Khóa | Khóa | Khóa |
| Appendices | Khóa | Khóa | Khóa | Khóa |
| Former Wage | Không sửa tay | Không sửa tay | Không sửa tay | Không sửa tay |
| Cấp nghỉ phép năm | Khóa | Khóa | Khóa | Khóa |
| Tài khoản Chi phí | Khóa | Khóa | Khóa | Khóa |
| Sổ nhật ký Lương | Khóa | Khóa | Khóa | Khóa |
| Vùng hành chính | Khóa | Khóa | Khóa | Khóa |
| Cấp bậc | Khóa | Khóa | Khóa | Khóa |
| Phần trăm thử việc | Khóa | Khóa | Khóa | Khóa |

Hệ thống cho phép thêm mới và chỉnh sửa hợp đồng khi ở trạng thái Mới.

Hệ thống cho phép xóa hợp đồng khi ở trạng thái Mới hoặc Đã hủy.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [UI]

### Tự động chạy và thông báo

Hệ thống thực hiện các tác vụ tự động định kỳ và gửi thông báo qua email cho Hợp đồng với các chi tiết sau:

#### Tác vụ tự động (Cron)
Hệ thống chạy các tác vụ sau với tần suất 1 ngày một lần:
*   Cập nhật trạng thái: Thực hiện cập nhật trạng thái cho các bản ghi hợp đồng.
*   Tạo bản ghi công việc còn thiếu: Hệ thống tự động tạo các bản ghi công việc còn thiếu.
*   Lưu trữ/Xóa dữ liệu lương dư thừa: Hệ thống thực hiện lưu trữ hoặc xóa các dữ liệu lương được tạo ra dư thừa.

Các tác vụ này chạy theo cấu hình khi cài [?].

#### Hành động tự động
Hệ thống hỗ trợ các hành động tự động sau trên Hợp đồng:
*   Yêu cầu ký: Gửi yêu cầu ký cho hợp đồng.
*   Báo cáo hợp đồng (DOCX): Xuất báo cáo hợp đồng dưới định dạng tệp Word.
*   Báo cáo hợp đồng (PDF): Xuất báo cáo hợp đồng dưới định dạng tệp PDF.
*   Báo cáo hợp đồng (Chọn mẫu): Mở giao diện chọn mẫu để xuất báo cáo hợp đồng.
*   Yêu cầu ký mẫu: Gửi yêu cầu ký mẫu cho hợp đồng.

#### Thông báo qua Email
Hệ thống tự động gửi các loại thông báo sau:
*   Thông báo sắp hết hạn hợp đồng lao động: Gửi đến email làm việc của nhân viên hoặc email liên hệ của người dùng liên quan.
*   Thông báo thời gian hết hạn thử việc: Gửi đến email làm việc của nhân viên hoặc email liên hệ của người dùng liên quan.
*   Mẫu email gửi đánh giá thử việc (7 ngày): Gửi đến địa chỉ email được chỉ định trong trường Email gửi đến.
*   Thông báo đánh giá hợp đồng hết hạn: Gửi đến email của quản lý bộ phận.
*   Thông báo mời ký số: Gửi thông báo mời ký số với nội dung hiển thị số lần nhắc nhở.

#### Theo dõi thay đổi
Hệ thống ghi lại lịch sử thay đổi cho các trường sau trên Hợp đồng:
*   Tên hợp đồng
*   Loại cấu trúc lương
*   Nhân viên
*   Chức vụ
*   Ngày bắt đầu
*   Ngày kết thúc
*   Kết thúc Thử việc
*   Thời gian làm việc
*   Lương cơ bản
*   Trạng thái
*   Kiểu Hợp đồng
*   Trạng thái kanban
*   Chịu trách nhiệm
*   Chế độ chấm công
*   Mã
*   Ngày kết thúc hợp đồng
*   Lương kèm ngày lễ
*   Lương chính thức
*   Chi phí hàng năm (Thực tế)
*   Chế độ Nhận diện Giờ tăng ca
*   Chế độ tiền cơ sở tính tăng ca
*   Tiền tính tăng ca
*   Cấu trúc lương
*   Cấu trúc Lương tháng 13
*   Lương tổng

#### Tác động phụ
Hệ thống ghi nhận các hành động sau khi có sự thay đổi dữ liệu:
*   Cập nhật trạng thái: Ghi lại lịch sử hoạt động và đăng thông báo.
*   Ghi dữ liệu: Đăng thông báo và ghi lại nguồn thay đổi.
*   Gửi thông báo hết hạn: Ghi lại việc gửi email.
*   Tạo phân bổ tích lũy: Đăng thông báo khi thực hiện tạo phân bổ tích lũy.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi thực hiện các thao tác trên Hợp đồng, hệ thống tự động tạo hoặc ghi các chứng từ sau:

Đăng ký Đóng góp từ Lương
Hệ thống tạo các bản ghi Đăng ký Đóng góp từ Lương dựa trên các loại đóng góp được cấu hình.
*   Điều kiện: Người dùng phải chọn nhân viên trước khi thực hiện.
*   Hành vi: Hệ thống kiểm tra các loại đóng góp hiện có, lọc ra các loại đóng góp mới chưa có trong danh sách và tạo mới. Sau đó, hệ thống cập nhật các bản ghi này vào Hợp đồng.
*   Xử lý bổ sung: Hệ thống gọi hàm chuẩn của Odoo để xử lý các logic liên quan đến đóng góp từ lương. Sau đó, hệ thống kiểm tra số tiền đóng góp dựa trên cơ sở đóng góp. Nếu cơ sở đóng góp thay đổi, hệ thống thực hiện thay đổi cơ sở đóng góp và chuyển trạng thái các bản ghi đang ở trạng thái Dự thảo sang Xác nhận.

Ngày nghỉ
Hệ thống tạo hoặc ghi dữ liệu vào Ngày nghỉ khi có thao tác cập nhật Hợp đồng.

Loại công
Hệ thống tạo hoặc ghi dữ liệu vào Loại công thông qua việc tính toán các bản ghi công việc.

Tạo lại công nhân viên
Hệ thống thực hiện tính toán lại các bản ghi công việc thông qua trình duyệt Tạo lại công nhân viên.

Phân bổ nghỉ phép
Hệ thống tạo dữ liệu Phân bổ nghỉ phép khi có thao tác cập nhật Hợp đồng.

Tệp đính kèm và Chứng từ khác
Hệ thống tạo Tệp đính kèm và Chứng từ khác thông qua việc tạo mẫu chữ ký.

Các thông tin về bút toán Nợ/Có, phiếu kho hoặc các tác vụ liên quan đến kế toán, kho, dự án, lương khác chưa xác định [?].

## Báo cáo liên quan

Mức tin cậy: [?]

### DS hợp đồng hiện hành
Mở tại menu Hợp đồng.
Người xem: chưa xác định [?].
Tham số lọc: chưa xác định [?].
Nguồn dữ liệu: Hợp đồng.
Điều kiện chọn dòng: chưa xác định [?].
Định dạng: chưa xác định [?].
Khổ giấy: chưa xác định [?].
In nhiều bản ghi: chưa xác định [?].
Ngôn ngữ in: chưa xác định [?].
Lưu bản in thành tệp đính kèm: chưa xác định [?].

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| hr contract manager | có | có | có | có |
| hr contract employee manager | có | - | - | - |
| Officer | có | - | - | - |
| TA(Talent Acquisition) | có | có | có | có |

Hệ thống phân quyền dựa trên quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Quyền truy cập mẫu dữ liệu được gộp từ các nhóm người dùng; người dùng cần thuộc ít nhất một nhóm có quyền để thực hiện thao tác. Quy tắc lọc bản ghi áp dụng cho mọi người nếu không thuộc nhóm nào, hoặc áp dụng cho nhóm cụ thể nếu có định nghĩa. Hệ thống kiểm tra đồng thời các quy tắc toàn cục và quy tắc nhóm.

Đối với dữ liệu đa công ty, hệ thống kiểm tra trường công ty trên mẫu dữ liệu và áp dụng quy tắc lọc theo công ty để đảm bảo người dùng chỉ thấy dữ liệu của công ty đang chọn. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền.

Người dùng thuộc nhóm Quản trị viên Hợp đồng có quyền xem, tạo, chỉnh sửa và xóa hợp đồng. Người dùng thuộc nhóm Quản lý Hợp đồng Nhân viên chỉ có quyền xem. Người dùng thuộc nhóm Nhân viên Tuyển dụng có quyền xem, tạo, chỉnh sửa và xóa hợp đồng có ứng viên. Người dùng thuộc nhóm Người dùng Lương chỉ có quyền xem.

> **Lưu ý:** Các quyền cụ thể của các vai trò khác chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Shift Schedule | Danh sách dòng con của chứng từ | Luân chuyển ca |
| Đề xuất lương | Danh sách dòng con của chứng từ | Gói lương Đề xuất |
| Dòng Kế hoạch Tăng ca | Danh sách dòng con của chứng từ | Chi tiết kế hoạch tăng ca |
| Phúc lợi hàng tháng | Danh sách dòng con của chứng từ | Phúc lợi của nhân viên trên hợp đồng |
| Appendices | Danh sách dòng con của chứng từ | Hợp đồng |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/HCM/hr_contract.md](../../_tech/HCM/hr_contract.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
