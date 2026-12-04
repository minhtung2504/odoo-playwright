---
title: Tất cả đề nghị tạm ứng/thanh toán
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: xb_approval_request_union:approval.request.union
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Tất cả đề nghị tạm ứng/thanh toán

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Phê duyệt → Quản lý → Tất cả đề nghị thanh toán.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để tổng hợp và theo dõi trạng thái của tất cả đề nghị tạm ứng và thanh toán trong hệ thống. Bộ phận quản lý và người phê duyệt sử dụng báo cáo này để kiểm soát tiến độ giải ngân và số dư còn lại của các yêu cầu. Dữ liệu được lấy từ các chứng từ đề nghị thanh toán và đề nghị tạm ứng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Phê duyệt → Quản lý → Tất cả đề nghị thanh toán | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích và hỗ trợ xem trực tiếp trên màn hình. Người dùng có thể xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các chứng từ trong bảng Đề nghị thanh toán (`hr_expense_sheet`) và Tạm ứng (`employee_advance`).
*   Hệ thống kết hợp dữ liệu từ hai bảng này thông qua phép toán `UNION`.
*   Các dòng dữ liệu được chọn dựa trên các trường thông tin bao gồm: mã đề nghị, nhân viên, phòng ban, đối tác, ngày yêu cầu, hạn thanh toán, loại tiền tệ, công ty, tổng số tiền, số tiền đã duyệt, người chịu trách nhiệm, người phê duyệt cuối cùng, người tạo, mức độ ưu tiên và quy trình phê duyệt.
*   Trạng thái thanh toán được phân loại thành: Đã thanh toán (`paid`), Thanh toán một phần (`partial`) và Chưa thanh toán (`not_paid`) dựa trên trường trạng thái thanh toán của đề nghị thanh toán.
*   Số tiền đã thanh toán và số tiền còn lại được tính toán dựa trên các trường số tiền thực tế và số tiền còn lại của đề nghị thanh toán, kết hợp với số tiền đã duyệt và số tiền còn lại của khoản tạm ứng.
*   Dữ liệu được lọc theo trạng thái hoạt động của chứng từ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách tổng hợp từ các đề nghị thanh toán và đề nghị tạm ứng. Dữ liệu được nhóm từ hai nguồn chính là Đề nghị thanh toán và Đề nghị tạm ứng.

Báo cáo được sắp xếp theo thứ tự thời gian của Ngày yêu cầu và Hạn thanh toán.

Các dòng tổng được hiển thị tại cuối mỗi nhóm dữ liệu để tổng hợp số liệu của từng loại đề nghị.

Các cột hiển thị bao gồm:
- Số hiệu (Code)
- Tên (Name)
- Nhân viên (Employee)
- Bộ phận (Department)
- Đối tác (Partner)
- Ngày yêu cầu (Date)
- Hạn thanh toán (Payment Deadline)
- Đơn vị tiền tệ (Currency)
- Công ty (Company)
- ID đề nghị thanh toán (Sheet ID)
- ID đề nghị tạm ứng (Advance ID)
- Tổng tiền (Total Amount)
- Số tiền đã duyệt (Approved Amount)
- Người chịu trách nhiệm (Responsible)
- Người duyệt cuối (Last Approver)
- Người tạo (Created By)
- ID tài khoản chịu trách nhiệm (Account Responsible ID)
- Độ ưu tiên (Priority)
- ID quy trình (Workflow ID)
- Trạng thái quy trình (X Workflow State)
- Nhóm nút (Group Node ID)
- Trạng thái thanh toán (Payment State)
- Trạng thái hoạt động (Active)
- Số tiền đã thanh toán (Paid Amount)
- Số tiền còn lại (Residual Amount)

Bảng cột:

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Số hiệu** | Code | `code` | Mã định danh của đề nghị | Lấy từ trường mã của đề nghị | Mã của đề nghị (`hr_expense_sheet.code`) |
| **Tên** | Name | `name` | Tên của đề nghị | Lấy từ trường tên của đề nghị | Tên của đề nghị (`hr_expense_sheet.name`) |
| **Nhân viên** | Employee | `employee_id` | Nhân viên yêu cầu | Lấy từ trường nhân viên | Nhân viên (`hr_expense_sheet.employee_id`) |
| **Bộ phận** | Department | `department_id` | Bộ phận yêu cầu | Lấy từ trường bộ phận | Bộ phận (`hr_expense_sheet.department_id`) |
| **Đối tác** | Partner | `partner_id` | Đối tác liên quan | Lấy từ trường đối tác | Đối tác (`hr_expense_sheet.partner_id`) |
| **Ngày yêu cầu** | Date | `date` | Ngày gửi yêu cầu | Lấy từ trường ngày yêu cầu | Ngày yêu cầu (`hr_expense_sheet.date_request`) |
| **Hạn thanh toán** | Payment Deadline | `payment_deadline` | Thời hạn thanh toán | Lấy từ trường hạn thanh toán | Hạn thanh toán (`hr_expense_sheet.payment_deadline`) |
| **Đơn vị tiền tệ** | Currency | `currency_id` | Loại tiền tệ sử dụng | Lấy từ trường đơn vị tiền tệ | Đơn vị tiền tệ (`hr_expense_sheet.currency_id`) |
| **Công ty** | Company | `company_id` | Công ty quản lý | Lấy từ trường công ty | Công ty (`hr_expense_sheet.company_id`) |
| **ID đề nghị thanh toán** | Sheet ID | `sheet_id` | Định danh đề nghị thanh toán | Lấy từ trường ID của đề nghị thanh toán | ID đề nghị thanh toán (`hr_expense_sheet.id`) |
| **ID đề nghị tạm ứng** | Advance ID | `advance_id` | Định danh đề nghị tạm ứng | Lấy từ trường ID của đề nghị tạm ứng | ID đề nghị tạm ứng (`employee_advance.id`) |
| **Tổng tiền** | Total Amount | `total_amount` | Tổng số tiền yêu cầu | Lấy từ trường tổng tiền | Tổng tiền (`hr_expense_sheet.total_amount`) |
| **Số tiền đã duyệt** | Approved Amount | `approved_amount` | Số tiền đã được phê duyệt | Lấy từ trường số tiền đã duyệt | Số tiền đã duyệt (`hr_expense_sheet.approved_amount`) |
| **Người chịu trách nhiệm** | Responsible | `responsible_id` | Nhân viên chịu trách nhiệm | Lấy từ trường người chịu trách nhiệm | Người chịu trách nhiệm (`hr_expense_sheet.responsible_id`) |
| **Người duyệt cuối** | Last Approver | `last_approver_id` | Nhân viên duyệt cuối | Lấy từ trường người duyệt cuối | Người duyệt cuối (`hr_expense_sheet.last_approver_id`) |
| **Người tạo** | Created By | `created_by` | Nhân viên tạo yêu cầu | Lấy từ trường người tạo | Người tạo (`hr_expense_sheet.create_uid`) |
| **ID tài khoản chịu trách nhiệm** | Account Responsible ID | `account_responsible_id` | Tài khoản chịu trách nhiệm | Lấy từ trường tài khoản chịu trách nhiệm | Tài khoản chịu trách nhiệm (`hr_expense_sheet.account_responsible_id`) |
| **Độ ưu tiên** | Priority | `priority` | Mức độ ưu tiên | Lấy từ trường độ ưu tiên | Độ ưu tiên (`hr_expense_sheet.priority`) |
| **ID quy trình** | Workflow ID | `workflow_id` | Quy trình phê duyệt | Lấy từ trường ID quy trình | ID quy trình (`hr_expense_sheet.expense_workflow_id`) |
| **Trạng thái quy trình** | X Workflow State | `x_workflow_state` | Trạng thái hiện tại của quy trình | Lấy từ trường trạng thái quy trình | Trạng thái quy trình (`hr_expense_sheet.x_workflow_state`) |
| **Nhóm nút** | Group Node ID | `group_node_id` | Nhóm nút quy trình | Lấy từ trường nhóm nút | Nhóm nút (`node.group_node_id`) |
| **Trạng thái thanh toán** | Payment State | `payment_state` | Trạng thái thanh toán hiện tại | Phân loại dựa trên trường trạng thái thanh toán | Trạng thái thanh toán (`hr_expense_sheet.payment_state`) |
| **Trạng thái hoạt động** | Active | `active` | Trạng thái kích hoạt | Lấy từ trường trạng thái hoạt động | Trạng thái hoạt động (`hr_expense_sheet.active`) |
| **Số tiền đã thanh toán** | Paid Amount | `paid_amount` | Số tiền đã thanh toán | Tính toán dựa trên số tiền còn lại và số tiền đã duyệt | Số tiền đã thanh toán (`paid_amount`) |
| **Số tiền còn lại** | Residual Amount | `residual_amount` | Số tiền còn lại chưa thanh toán | Tính toán dựa trên số tiền còn lại | Số tiền còn lại (`residual_amount`) |

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tên | Name | `name` | Tên của đề nghị thanh toán hoặc đề nghị tạm ứng. | Lấy từ trường name của bảng hr_expense_sheet hoặc advance.label của bảng employee_advance. | Tên của đề nghị (name) | [?] |
| Mã | Code | `code` | Mã định danh của đề nghị. | Lấy từ trường code của bảng hr_expense_sheet hoặc advance.name của bảng employee_advance. | Mã của đề nghị (code) | [?] |
| Người đề nghị | Requestor | `employee_id` | Nhân viên thực hiện yêu cầu. | Lấy từ trường employee_id của bảng hr_expense_sheet hoặc advance.employee_id của bảng employee_advance. | Người đề nghị (employee_id) | [?] |
| Phòng ban | Department | `department_id` | Phòng ban của người đề nghị. | Lấy từ trường department_id của bảng hr_expense_sheet hoặc advance.department_id của bảng employee_advance. | Phòng bận của người đề nghị (department_id) | [?] |
| Đối tượng thụ hưởng | Partner | `partner_id` | Đối tượng thụ hưởng của đề nghị. | Lấy từ trường Đối tượng thụ hưởng (partner_id). | Đối tượng thụ hưởng (partner_id) | [Code] |
| Ngày đề nghị | Date Request | `date` | Ngày gửi đề nghị. | Lấy từ trường Ngày đề nghị (date). | Ngày đề nghị (date) | [Code] |
| Hạn chót TT | Payment Deadline | `payment_deadline` | Thời hạn thanh toán của đề nghị. | Lấy từ trường Hạn chót TT (payment_deadline). | Hạn chót TT (payment_deadline) | [Code] |
| Tiền tệ | Currency | `currency_id` | Đơn vị tiền tệ của đề nghị. | Lấy từ trường Tiền tệ (currency_id). | Tiền tệ (currency_id) | [Code] |
| Công ty | Company | `company_id` | Công ty quản lý đơn vị. | Lấy từ trường company_id. | Công ty quản lý đơn vị (company_id) | [Code] |
| Đề nghị thanh toán | Sheet Report | `sheet_id` | Đề nghị thanh toán có ID. | Lấy từ trường sheet_id. | Đề nghị thanh toán có ID (sheet_id) | [Code] |
| Đề nghị tạm ứng | Employee Advance | `advance_id` | Đề nghị tạm ứng có ID. | Lấy từ trường advance_id. | Đề nghị tạm ứng có ID (advance_id) | [Code] |
| Tổng tiền | Total Amount | `total_amount` | Tổng số tiền của đề nghị. | Lấy từ trường total_amount. | Tổng tiền (total_amount) | [Code] |
| Số tiền được duyệt | Approved Amount | `approved_amount` | Số tiền được phê duyệt cho đề nghị. | Lấy từ trường approved_amount. | Số tiền được duyệt (approved_amount) | [Code] |
| Số tiền đã thanh toán | Paid Amount | `paid_amount` | Số tiền đã thực hiện thanh toán. | Lấy từ trường paid_amount. | Số tiền đã thanh toán (paid_amount) | [Code] |
| Số tiền còn lại | Remaining Amount | `residual_amount` | Số tiền còn lại sau khi thanh toán. | Lấy từ trường residual_amount. | Số tiền còn lại (residual_amount) | [Code] |
| Người chịu trách nhiệm | Responsible | `responsible_id` | Người chịu trách nhiệm cho đề nghị. | Lấy từ trường responsible_id. | Người chịu trách nhiệm (responsible_id) | [Code] |
| Được tạo bởi | Created By | `created_by` | Người tạo đề nghị. | Lấy từ trường created_by. | Người tạo đề nghị (create_uid) | [Code] |
| Ưu tiên | Priority | `priority` | Mức độ ưu tiên của đề nghị. | Lấy từ trường priority. | Mức độ ưu tiên (priority) | [Code] |
| Quy trình | Workflow | `workflow_id` | Quy trình phê duyệt của đề nghị. | Lấy từ trường expense_workflow_id. | Quy trình phê duyệt (expense_workflow_id) | [Code] |
| Người duyệt gần nhất | Last Approver | `last_approver_id` | Người phê duyệt cuối cùng. | Lấy từ trường last_approver_id. | Người phê duyệt cuối cùng (last_approver_id) | [Code] |
| Trạng thái quy trình | Workflow State | `x_workflow_state` | Cho biết trạng thái hiện tại của yêu cầu trong quy trình phê duyệt. | Lấy từ trường x_workflow_state trên bảng hr_expense_sheet hoặc employee_advance. | Trạng thái quy trình (x_workflow_state) | [Code] |
| Trạng thái | Status | `group_node_id` | Cho biết trạng thái thanh toán của yêu cầu. | Tính dựa trên trường payment_state: nếu là 'paid' thì trả về 'paid', nếu là 'partial' thì trả về 'partial', còn lại là 'not_paid'. | Trạng thái (group_node_id) | [Code] |
| Kế Toán Phụ Trách | Assigned Accountant | `account_responsible_id` | Cho biết người phụ trách kế toán cho yêu cầu này. | Lấy từ trường account_responsible_id. | Kế Toán Phụ Trách (account_responsible_id) | [Code] |
| Đang hoạt động | Active | `active` | Cho biết yêu cầu có đang hoạt động hay không. | Lấy từ trường active. | Đang hoạt động (active) | [Code] |
| Trạng thái thanh toán | Payment Status | `payment_state` | Cho biết trạng thái thanh toán của đề nghị. | Lấy từ trường payment_state. Nếu giá trị là 'paid' thì hiển thị 'paid', nếu là 'partial' thì hiển thị 'partial', còn lại hiển thị 'not_paid'. | Trạng thái thanh toán (payment_state) | [Code] |
| Dự án | Business Plan | `project_analytic_ids` | Cho biết dự án liên quan đến đề nghị. | Lấy từ trường project_analytic_ids. | Dự án (project_analytic_ids) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Truy cập báo cáo tại: Phê duyệt → Quản lý → Tất cả đề nghị thanh toán.

Báo cáo này hiển thị danh sách tổng hợp các đề nghị thanh toán và đề nghị tạm ứng từ các loại chứng từ khác nhau. Hệ thống gộp dữ liệu từ bảng Đề nghị thanh toán và Đề nghị tạm ứng để người dùng có cái nhìn tổng thể về các yêu cầu đang chờ xử lý hoặc đã xử lý.



#### Ví dụ

Ví dụ số liệu minh họa cho báo cáo:

| Tên | Mã | Người đề nghị | Phòng ban | Đối tượng thụ hưởng | Ngày đề nghị | Hạn chót TT | Tiền tệ | Công ty | Đề nghị thanh toán | Đề nghị tạm ứng | Tổng tiền | Số tiền được duyệt | Số tiền đã thanh toán | Số tiền còn lại | Người chịu trách nhiệm | Được tạo bởi | Ưu tiên | Quy trình | Người duyệt gần nhất | Trạng thái quy trình | Trạng thái |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mua máy tính | REQ001 | Nguyễn Văn A | IT | Công ty X | 01/01/2024 | 10/01/2024 | VND | Công ty X | 101 | - | 20,000,000 | 20,000,000 | 0 | Trần Văn B | Admin | Cao | Quy trình 1 | Trần Văn B | Đang xử lý | paid |
| Tạm ứng lương | ADV002 | Trần Thị B | Nhân sự | Công ty X | 02/01/2024 | 05/01/2024 | VND | Công ty X | - | 5,000,000 | 5,000,000 | 0 | 5,000,000 | Trần Văn B | Admin | Trung bình | Quy trình 1 | - | Đang xử lý | not_paid |

Kiểm tra phép tính:
20,000,000 (Tổng tiền) - 20,000,000 (Số tiền đã thanh toán) = 0 (Số tiền còn lại)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Phê duyệt → Quản lý → Tất cả đề nghị thanh toán | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Tổng tiền lấy từ đâu?
Lấy từ trường total_amount. Nguồn: Tổng tiền. Xem mục 7.

#### Cột Số tiền được duyệt lấy từ đâu?
Lấy từ trường approved_amount. Nguồn: Số tiền được duyệt. Xem mục 7.

#### Cột Số tiền đã thanh toán lấy từ đâu?
Lấy từ trường paid_amount. Nguồn: Số tiền đã thanh toán. Xem mục 7.

#### Cột Số tiền còn lại lấy từ đâu?
Lấy từ trường residual_amount. Nguồn: Số tiền còn lại. Xem mục 7.

#### Cột Tên lấy từ đâu?
Lấy từ trường name của bảng hr_expense_sheet hoặc advance.label của bảng employee_advance. Nguồn: Tên của đề nghị (name). Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng. Người dùng sử dụng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7 để phân tích dữ liệu.

#### Vì sao báo cáo thiếu dòng tổng?
Hệ thống không thiết lập dòng tổng riêng. Người dùng thực hiện phân tích bằng cách sử dụng ô tìm kiếm, bộ lọc và báo cáo dạng phân tích.

#### Vì sao báo cáo thiếu dòng lình?
Báo cáo không có dòng tổng riêng. Người dùng sử dụng ô tìm kiếm, bộ lọc và báo cáo dạng phân tích để xem dữ liệu.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
