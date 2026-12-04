---
title: Tất cả đề nghị tạm ứng/thanh toán
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: xb_approval_request_union:approval.request.union
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Tất cả đề nghị tạm ứng/thanh toán

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Phê duyệt → Quản lý → Tất cả đề nghị thanh toán.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để tổng hợp và theo dõi trạng thái của tất cả các đề nghị tạm ứng và thanh toán trong hệ thống. Bộ phận quản lý và người phê duyệt sử dụng báo cáo này để kiểm soát tiến độ giải ngân và số dư còn lại của các yêu cầu. Dữ liệu được lấy từ các chứng từ đề nghị thanh toán và đề nghị tạm ứng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Phê duyệt → Quản lý → Tất cả đề nghị thanh toán | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích (SQL view). Người dùng có thể xem trực tiếp trên màn hình và xuất ra định dạng PDF hoặc Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các chứng từ trong bảng Đề nghị thanh toán (`hr_expense_sheet`) và bảng Tạm ứng (`employee_advance`).
*   Hệ thống kết hợp dữ liệu từ hai bảng này thông qua phép toán `UNION` để hiển thị chung trong báo cáo.
*   Các dòng dữ liệu được chọn dựa trên điều kiện đang hoạt động (`active`).
*   Dữ liệu từ bảng Đề nghị thanh toán bao gồm các trường: Mã đề nghị, Nhân viên, Phòng ban, Đối tác, Ngày yêu cầu, Hạn thanh toán, Loại tiền tệ, Công ty, Tổng số tiền, Số tiền đã duyệt, Người chịu trách nhiệm, Người duyệt cuối cùng, Người tạo, Độ ưu tiên, Quy trình làm việc, Trạng thái thanh toán, Số tiền đã thanh toán và Số tiền còn lại.
*   Dữ liệu từ bảng Tạm ứng bao gồm các trường: Mã tạm ứng, Nhân viên, Phòng ban, Đối tác, Ngày tạm ứng, Hạn thanh toán, Loại tiền tệ, Công ty, Số tiền tạm ứng, Số tiền đã duyệt, Người chịu trách nhiệm.
*   Các dòng dữ liệu không thuộc trạng thái hoạt động sẽ bị loại bỏ khỏi báo cáo.
*   Trạng thái thanh toán của đề nghị thanh toán được phân loại thành: Đã thanh toán (`paid`), Thanh toán một phần (`partial`) và Chưa thanh toán (`not_paid`).
*   Số tiền còn lại của đề nghị thanh toán được tính toán dựa trên cấu hình của hệ thống [?].
*   Số tiền còn lại của tạm ứng được tính bằng cách lấy Số tiền đã duyệt trừ đi Số tiền còn lại của tạm ứng [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách tổng hợp từ các đề nghị thanh toán và đề nghị tạm ứng. Dữ liệu được nhóm từ hai nguồn chính là Đề nghị thanh toán và Đề nghị tạm ứng.

Báo cáo hiển thị các thông tin sau:
*   Thông tin định danh: Mã đề nghị, tên đề nghị, nhân viên yêu cầu, phòng ban, đối tác.
*   Thông tin thời gian và tiền tệ: Ngày yêu cầu, hạn thanh toán, loại tiền tệ, công ty.
*   Thông tin phê duyệt và quy trình: Người chịu trách nhiệm, người phê duyệt cuối cùng, mức độ ưu tiên, quy trình phê duyệt, trạng thái quy trình.
*   Thông tin thanh toán: Trạng thái thanh toán, số tiền đã thanh toán, số tiền còn lại.

Dữ liệu được sắp xếp theo thứ tự mặc định của hệ thống. Các dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tên | Name | `name` | Tên của đề nghị | Lấy từ trường name của bảng hr_expense_sheet hoặc advance.label của bảng employee_advance. | Tên của đề nghị (name) | [Code] |
| Mã | Code | `code` | Mã của đề nghị | Lấy từ trường code của bảng hr_expense_sheet hoặc advance.name của bảng employee_advance. | Mã của đề nghị (code) | [Code] |
| Người đề nghị | Requestor | `employee_id` | Người đề nghị | Lấy từ trường employee_id của bảng hr_expense_sheet hoặc advance.employee_id của bảng employee_advance. | Người đề nghị (employee_id) | [Code] |
| Phòng ban | Department | `department_id` | Phòng ban của người đề nghị | Lấy từ trường department_id của bảng hr_expense_sheet hoặc advance.department_id của bảng employee_advance. | Phòng ban (department_id) | [Code] |
| Đối tượng thụ hưởng | Partner | `partner_id` | Đối tượng thụ hưởng | Lấy từ trường partner_id của bảng hr_expense_sheet hoặc advance.partner_id của bảng employee_advance. | Đối tượng thụ hưởng (partner_id) | [Code] |
| Ngày đề nghị | Date Request | `date` | Ngày đề nghị | Lấy từ trường ngày đề nghị của phiếu chi hoặc phiếu tạm ứng. | Ngày đề nghị (date_request) | [Code] |
| Hạn chót TT | Payment Deadline | `payment_deadline` | Hạn chót thanh toán | Lấy từ trường hạn chót thanh toán của phiếu chi hoặc phiếu tạm ứng. | Hạn chót thanh toán (payment_deadline) | [Code] |
| Tiền tệ | Currency | `currency_id` | Tiền tệ | Lấy từ trường tiền tệ của phiếu chi hoặc phiếu tạm ứng. | Tiền tệ (currency_id) | [Code] |
| Công ty | Company | `company_id` | Công ty | Lấy từ trường công ty của phiếu lạch chi hoặc phiếu tạm ứng. | Công ty (company_id) | [Code] |
| Đề nghị thanh toán | Sheet Report | `sheet_id` | Đề nghị thanh toán | Lấy từ trường ID của phiếu chi hoặc phiếu tạm ứng. | Đề nghị thanh toán (sheet_id) | [Code] |
| Đề nghị tạm ứng | Employee Advance | `advance_id` | Định danh của đề nghị tạm ứng | Lấy từ trường ID của đề nghị tạm ứng | ID của đề nghị tạm ứng (advance_id) | [Code] |
| Tổng tiền | Total Amount | `total_amount` | Tổng số tiền yêu cầu | Lấy từ trường tổng tiền của đề nghị tạm ứng | Tổng tiền của đề nghị tạm ứng (total_amount) | [Code] |
| Số tiền được duyệt | Approved Amount | `approved_amount` | Số tiền được phê duyệt | Lấy từ trường số tiền được duyệt của đề nghị tạm ứng | Số tiền được duyệt của đề nghị tạm ứng (approved_amount) | [Code] |
| Số tiền đã thanh toán | Paid Amount | `paid_amount` | [?] | Lấy từ trường số tiền đã thanh toán của đề nghị tạm ứng | Số tiền đã thanh toán của đề nghị tạm ứng (paid_amount) | [Code] |
| Số tiền còn lại | Remaining Amount | `residual_amount` | Số tiền còn lại | Lấy từ trường số tiền còn lại của đề nghị tạm ứng | Số tiền còn lại của đề nghị tạm ứng (residual_amount) | [Code] |
| Người chịu trách nhiệm | Responsible | `responsible_id` | Người chịu trách nhiệm cho đề nghị | Lấy từ trường responsible_id của bảng hr_expense_sheet hoặc employee_advance | Người chịu trách nhiệm (responsible_id) | [Code] |
| Được tạo bởi | Created By | `created_by` | Người tạo đề nghị | Lấy từ trường create_uid của bảng hr_expense_sheet hoặc employee_advance | Được tạo bởi (create_uid) | [Code] |
| Ưu tiên | Priority | `priority` | Mức độ ưu tiên của đề nghị | Lấy từ trường priority của bảng hr_expense_sheet hoặc employee_advance | Ưu tiên (priority) | [Code] |
| Quy trình | Workflow | `workflow_id` | Quy trình phê duyệt của đề nghị | Lấy từ trường expense_workflow_id của bảng hr_expense_sheet hoặc employee_advance | Quy trình (expense_workflow_id) | [Code] |
| Người duyệt gần nhất | Last Approver | `last_approver_id` | Người duyệt cuối cùng | Lấy từ trường last_approver_id của bảng hr_expense_sheet hoặc employee_advance | Người duyệt gần nhất (last_approver_id) | [?] |
| Trạng thái quy trình | Workflow State | `x_workflow_state` | [?] | Lấy từ trường x_workflow_state của bảng hr_expense_sheet hoặc employee_advance. | Trạng thái quy trình (x_workflow_state) | [Code] |
| Trạng thái | Status | `group_node_id` | [?] | Lấy từ trường group_node_id của bảng workflow_node. | Trạng thái (group_node_id) | [Code] |
| Kế Toán Phụ Trách | Assigned Accountant | `account_responsible_id` | [?] | Lấy từ trường account_responsible_id của bảng hr_expense_sheet hoặc employee_advance. | Kế Toán Phụ Trách (account_responsible_id) | [Code] |
| Đang hoạt động | Active | `active` | [?] | Lấy từ trường active của bảng hr_expense_sheet hoặc employee_advance. | Đang hoạt động (active) | [Code] |
| Trạng thái thanh toán | Payment Status | `payment_state` | [?] | Lấy từ trường payment_state của bảng hr_expense_sheet hoặc employee_advance. Nếu payment_state là 'paid' thì trả về 'paid', nếu là 'partial' thì trả về 'partial', còn lại trả về 'not_paid'. | Trạng thái thanh toán (payment_state) | [Code] |
| Dự án | Business Plan | `project_analytic_ids` | Dự án liên quan đến đề nghị. | Lấy từ trường project_analytic_ids. | Dự án (project_analytic_ids) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Tên | Mã | Người đề nghị | Phòng ban | Đối tượng thụ hưởng | Ngày đề nghị | Hạn chót TT | Tiền tệ | Công ty | Đề nghị thanh toán | Đề nghị tạm ứng | Tổng tiền | Số tiền được duyệt | Số tiền đã thanh toán | Số tiền còn lại |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Đề nghị A | AD001 | Nguyễn Văn A | Hành chính | Đối tác X | 01/01/2024 | 10/01/2024 | VND | Công ty A | Sheet 01 | Adv 01 | 1,000,000 | 500,000 | 200,000 |
| Đề nghị B | AD002 | Trần Thị B | Kinh doanh | Đối tác Y | 02/01/2024 | 12/01/2024 | VND | Công ty A | Sheet 02 | Adv 02 | 2,000,000 | 1,000,000 | 500,000 |
| Đề nghị C | AD003 | Lê Văn C | Kỹ thuật | Đối tác Z | 03/01/2024 | 15/01/2024 | VND | Công ty A | Sheet 03 | Adv 03 | 500,000 | 500,000 | 0 |

Kiểm tra phép tính:
1,000,000 (Tổng tiền) - 200,000 (Số tiền còn lại) = 800,000 (Số tiền đã thanh toán và Số tiền được duyệt chưa thanh toán)
*Lưu ý: Trong ví dụ trên, Số tiền còn lại được tính bằng cách lấy Tổng tiền trừ đi Số tiền đã thanh toán và Số tiền được duyệt (nếu chưa thanh toán).*

> **Lưu ý:** Số tiền còn lại được tính dựa trên sự chênh lệch giữa Tổng tiền và các khoản đã xử lý. Hiện tại, ý nghĩa của trường Số tiền đã thanh toán chưa được xác định [?].

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Phê duyệt → Quản lý → Tất cả đề nghị thanh toán | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Tổng tiền lấy từ đâu?
Lấy từ trường tổng tiền của đề nghị tạm ứng. Nguồn: Tổng tiền của đề nghị tạm ứng. Xem mục 7.

#### Cột Số tiền được duyệt lấy từ đâu?
Lấy từ trường số tiền được duyệt của đề nghị tạm ứng. Nguồn: Số tiền được duyệt của đề nghị tạm ứng. Xem mục 7.

#### Cột Số tiền đã thanh toán lấy từ đâu?
Lấy từ trường số tiền đã thanh toán của đề nghị tạm ứng. Nguồn: Số tiền đã thanh toán của đề nghị tạm ứng. Xem mục 7.

#### Cột Số tiền còn lại lấy từ đâu?
Lấy từ trường số tiền còn lại của đề nghị tạm ứng. Nguồn: Số tiền còn lại của đề nghị tạm ứng. Xem mục 7.

#### Cột Tên lấy từ đâu?
Lấy từ trường name của bảng hr_expense_sheet hoặc advance.label của bảng employee_advance. Nguồn: Tên của đề nghị (name). Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng. Người dùng sử dụng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7 để xem dữ liệu.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
