---
title: F4 - Payment & Advance Summary (XLSX)
linh_vuc: Dự án & Thi công
loai: bao_cao
bao_cao: -
report_id: xb_subcontractor_contract_advance_payment_request:f4_ipc_construction_report_action_report_xlsx
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# F4 - Payment & Advance Summary (XLSX)

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo F4 - Payment & Advance Summary (XLSX) được sử dụng để tổng hợp và theo dõi các khoản tạm ứng và thanh toán trong quá trình thi công dự án. Báo cáo này phục vụ cho bộ phận quản lý dự án và kế toán để kiểm soát dòng tiền. Dữ liệu báo cáo được trích xuất từ các chứng từ thanh toán và tạm ứng liên quan đến đơn hàng/hợp đồng thi công.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. Bố cục lấy từ file mẫu f4_ipc_construction_report_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được trích xuất từ mẫu chứng từ Báo cáo thanh toán nội bộ.

*   Hệ thống lấy dữ liệu từ mẫu chứng từ Báo cáo thanh toán nội bộ.
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng dựa trên danh sách các bản ghi liên quan đến `ipc_ids` có trạng thái đã thanh toán (`is_paid`).
*   Các dòng con được lọc dựa trên điều kiện `is_paid` và được sắp xếp theo ID.
*   Báo cáo không có bộ lọc.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bao gồm tiêu đề và các hàng tiêu đề cột. Các ô gộp được thiết lập để hiển thị thông tin chung cho các nhóm dữ liệu liên quan.

#### Phần thân
Phần thân báo cáo hiển thị danh sách các dòng dữ liệu dựa trên vòng lặp từ các bản ghi thanh toán và tiến độ thanh toán. Các dòng được sắp xếp theo thứ tự ID của bản ghi. Báo cáo hiển thị các thông tin sau:
- Số thứ tự
- Nội dung
- Đơn vị tính
- Giá trị tạm ứng, Thanh toán
- Các thông tin chi tiết khác từ các bản ghi liên quan như tên dự án, gói thầu, số tham chiếu hợp đồng, tên nhà thầu và cột mốc thanh toán.

Báo cáo hiển thị 12 cột dữ liệu. Các nhóm tiêu đề gộp được sử dụng để trình bày các thông tin liên quan đến nội dung và giá trị thanh toán.

#### Phần cuối
Chưa xác định [?]

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| (cột 1) | - | `data['_object_'].project_id.name or ''` | Cho biết tên dự án. | Lấy từ trường tên dự án (project_id.name). | Tên dự án (project_id.name) | [Code] |
| (cột 1) | - | `data['_object_'].project_id.name or ''` | Cho biết tên dự án. | Lấy từ trường tên dự án (project_id.name). | Tên dự án (project_id.name) | [Code] |
| (cột 1) | - | `data['_object_'].project_id.name or ''` | Cho biết tên dự án. | Lấy từ trường tên dự án (project_id.name). | Tên dự án (project_id.name) | [Code] |
| (cột 1) | - | `data['_object_'].purchase_order_id.construction_package or ''` | Cho biết gói thầu xây dựng. | Lấy từ trường gói thầu xây dựng (purchase_order_id.construction_package). | Gói thầu xây dựng (purchase_order_id.construction_package) | [Code] |
| (cột 1) | - | `data['_object_'].purchase_order_id.contract_ref_no or '' ; data['_object_'].purchase_order_id.contract_date.strftime('Ng` | Số và ngày của hợp đồng. | Lấy mã số hợp đồng và ngày hợp đồng từ đơn mua hàng. Nếu không có ngày hợp đồng thì để trống. | Số và ngày hợp đồng (purchase_order_id.contract_ref_no, purchase_order_id.contract_date) | [Code] |
| (cột 1) | - | `data['_object_'].contractor_id.name or ''` | Tên nhà thầu. | Lấy tên từ trường nhà thầu. | Tên nhà thầu (contractor_id.name) | [Code] |
| (cột 1) | - | `data['_object_'].contractor_id.name or ''` | Tên nhà thầu. | Lấy tên từ trường nhà thầu. | Tên nhà thầu (contractor_id.name) | [Code] |
| (cột 1) | - | `data['_object_'].payment_milestone or ''` | Cột mốc thanh toán. | Lấy giá trị từ trường cột mốc thanh toán. | Cột mốc thanh toán (payment_milestone) | [Code] |
| (cột 10) | - | `v.name or ''` | Cột này hiển thị tên của sổ nhật ký. | Lấy từ trường tên của sổ nhật ký (journal_id). | Tên của sổ nhật ký (journal_id) | [Code] |
| (cột 10) | - | `v.name or ''` | Cột này hiển thị tên của sổ nhật ký. | Lấy từ trường tên của sổ nhật ký (journal_id). | Tên của sổ nhật ký (journal_id) | [Code] |
| (cột 10) | - | `v.name or ''` | Cột này hiển thị tên của sổ nhật ký. | Lấy từ trường tên của sổ nhật ký (journal_id). | Tên của sổ nhật ký (journal_id) | [Code] |
| Stt / 1 | - | `'1.' + str(index + 1)` | Cột này hiển thị số thứ tự. | Tính bằng cách lấy chỉ số của vòng lặp cộng thêm 1. | Số thứ tự (index) | [Code] |
| Nội dung / Tạm ứng | - | `sheet.name or ''` | Cho biết nội dung của dòng dữ liệu. | Lấy từ trường name của sheet. | Nội dung của sheet (sheet.name) | [Code] |
| ĐVT | - | `sheet.currency_id.name or ''` | Cho biết đơn vị tính. | Lấy từ trường name của currency_id. | Đơn vị tính của currency_id (sheet.currency_id.name) | [Code] |
| Giá trị tạm ứng,Thanh toán | - | `data['_tools_'].formatLang((sheet.approved_amount if sheet.initial_advance else sheet.paid_amount) or 0, digits=0)` | Cho biết giá trị của dòng dữ liệu. | Nếu là tạm ứng thì lấy giá trị từ trường approved_amount, nếu không thì lấy giá trị từ trường paid_amount. | Giá trị tạm ứng hoặc thanh toán (sheet.approved_amount, sheet.paid_amount) | [Code] |
| Stt / 1 | - | `'1.' + str(index + 1)` | Cho biết số thứ tự của dòng dữ liệu. | Lấy chỉ số của vòng lặp cộng thêm 1. | Số thứ tự (index + 1) | [Code] |
| Nội dung / Tạm ứng | - | `sheet.name or ''` | Cho biết nội dung hoặc tên loại tạm ứng/thanh toán. | Lấy từ trường tên của sheet. | Tên của sheet (sheet.name) | [Code] |
| ĐVT | - | `sheet.currency_id.name or ''` | Cho biết đơn vị tiền tệ của dòng dữ liệu. | Lấy từ tên đơn vị tiền tệ của sheet. | Tên đơn vị tiền tệ của sheet (sheet.currency_id.name) | [Code] |
| Giá trị tạm ứng,Thanh toán | - | `data['_tools_'].formatLang((sheet.approved_amount if sheet.initial_advance else sheet.paid_amount) or 0, digits=0)` | Cho biết giá trị số tiền của dòng dữ liệu. | Nếu là tạm ứng thì lấy giá trị phê duyệt, nếu không thì lấy giá trị thanh toán. | Giá trị phê duyệt hoặc thanh toán (sheet.approved_amount/sheet.paid_amount) | [Code] |
| Stt / 1 | - | `'1.' + str(index + 1)` | Cho biết số thứ tự của dòng dữ liệu. | Tính bằng cách lấy chỉ số của vòng lặp cộng 1. | Số thứ tự (index + 1) | [Code] |
| Nội dung / Tạm ứng | - | `sheet.name or ''` | Cho biết nội dung của dòng dữ liệu. | Lấy từ trường tên của sheet. | Nội dung / Tạm ứng (sheet.name) | [Code] |
| ĐVT | - | `sheet.currency_id.name or ''` | Cho biết đơn vị tính của dòng dữ liệu. | Lấy từ trường tên loại tiền tệ. | ĐVT (sheet.currency_id.name) | [Code] |
| Giá trị tạm ứng,Thanh toán | - | `data['_tools_'].formatLang((sheet.approved_amount if sheet.initial_advance else sheet.paid_amount) or 0, digits=0)` | Cho biết giá trị của dòng dữ liệu. | Nếu là tạm ứng thì lấy giá trị tạm ứng, nếu không thì lấy giá trị thanh toán. | Giá trị tạm ứng,Thanh toán (sheet.approved_amount nếu sheet.initial_advance khác 0, nếu không thì sheet.paid_amount) | [Code] |
| 2 | - | `'2.' + str(index + 1)` | Số thứ tự của dòng dữ liệu. | Lấy số thứ tự từ biến index cộng 1. | 2 (str(index + 1)) | [Code] |
| Thanh toán | - | `ipc.payment_milestone or ''` | Cho biết cột mốc thanh toán. | Lấy từ trường payment_milestone của đối tượng ipc. | Cột mốc thanh toán (payment_milestone) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `ipc.currency_id.name or ''` | Cho biết đơn vị tiền tệ của thanh toán. | Lấy từ trường currency_id.name của đối tượng ipc. | Đơn vị tiền tệ (currency_id.name) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(ipc.executed_value_before_vat_amount or 0, digits=0)` | Cho biết giá trị thanh toán trước thuế. | Lấy từ trường executed_value_before_vat_amount của đối tượng ipc. | Giá trị thanh toán trước thuế (executed_value_before_vat_amount) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(ipc.executed_value_vat_amount or 0, digits=0)` | Cho biết giá trị thanh toán sau thuế. | Lấy từ trường executed_value_vat_amount của đối tượng ipc. | Giá trị thanh toán sau thuế (executed_value_vat_amount) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(ipc.executed_value_after_vat_amount or 0, digits=0)` | Cho biết tổng giá trị thanh toán sau thuế. | Lấy giá trị từ trường executed_value_after_vat_amount. | Tổng giá trị thanh toán sau thuế (executed_value_after_vat_amount) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(ipc.advance_recovery_amount or 0, digits=0)` | Cho biết số tiền thu hồi tạm ứng. | Lấy giá trị từ trường advance_recovery_amount. | Số tiền thu hồi tạm ứng (advance_recovery_amount) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(ipc.deduction_amount or 0, digits=0)` | Cho biết số tiền khấu trừ. | Lấy giá trị từ trường deduction_amount. | Số tiền khấu trừ (deduction_amount) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(ipc.retention_ids.filtered(lambda r: r.journal_id.id == v.id)[:1].planned_amount or 0, digits` | Cho biết số tiền giữ lại. | Lấy giá trị planned_amount từ bản ghi retention_ids có journal_id trùng với v.id. | Số tiền giữ lại (planned_amount) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(ipc.current_payment_amount or 0, digits=0)` | Cho biết số tiền thanh toán. | Lấy giá trị từ trường current_payment_amount của đối tượng ipc. | Số tiền thanh toán hiện tại (current_payment_amount) | [Code] |
| 2 | - | `'2.' + str(index + 1)` | Số thứ tự của dòng thanh toán. | Lấy số thứ tự từ biến index và cộng thêm 1. | Số thứ tự (index) | [Code] |
| Thanh toán | - | `ipc.payment_milestone or ''` | Cho biết cột mốc thanh toán. | Lấy giá trị từ trường payment_milestone của đối tượng ipc. | Cột mốc thanh toán (payment_milestone) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `ipc.currency_id.name or ''` | Cho biết đơn vị tiền tệ của thanh toán. | Lấy giá trị từ trường name của đối tượng currency_id. | Tên đơn vị tiền tệ (currency_id.name) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(ipc.executed_value_before_vat_amount or 0, digits=0)` | Số tiền thanh toán trước thuế. | Lấy giá trị từ trường executed_value_before_vat_amount. | Giá trị thanh toán trước thuế (executed_value_before_vat_amount) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(ipc.executed_value_vat_amount or 0, digits=0)` | Số tiền thuế GTGT. | Lấy giá trị từ trường executed_value_vat_amount. | Giá trị thuế GTGT (executed_value_vat_amount) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(ipc.executed_value_after_vat_amount or 0, digits=0)` | Số tiền thanh toán sau thuế. | Lấy giá trị từ trường executed_value_after_vat_amount. | Giá trị thanh toán sau thuế (executed_value_after_vat_amount) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(ipc.advance_recovery_amount or 0, digits=0)` | Số tiền thu hồi tạm ứng. | Lấy giá trị từ trường advance_recovery_amount. | Giá trị thu hồi tạm ứng (advance_recovery_amount) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(ipc.deduction_amount or 0, digits=0)` | Cho biết số tiền khấu trừ. | Lấy giá trị từ trường deduction_amount của đối tượng ipc. | Số tiền khấu trừ (deduction_amount) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(ipc.retention_ids.filtered(lambda r: r.journal_id.id == v.id)[:1].planned_amount or 0, digits` | Cho biết số tiền giữ lại. | Lọc các bản ghi retention_ids có journal_id trùng với v.id và lấy planned_amount của bản ghi đầu tiên. | Số tiền giữ lại (planned_amount) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(ipc.current_payment_amount or 0, digits=0)` | Cho biết số tiền thanh toán hiện tại. | Lấy giá trị từ trường current_payment_amount của đối tượng ipc. | Số tiền thanh toán hiện tại (current_payment_amount) | [Code] |
| 2 | - | `'2.' + str(index + 1)` | Số thứ tự của mục thanh toán. | Lấy chỉ số index cộng 1 và nối với chuỗi '2.'. | Số thứ tự (index) | [Code] |
| Thanh toán | - | `ipc.payment_milestone or ''` | Cho biết mốc thanh toán của hồ sơ thanh toán. | Lấy từ trường payment_milestone của đối tượng. | Mốc thanh toán (payment_milestone) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `ipc.currency_id.name or ''` | Cho biết đơn vị tiền tệ của hồ sơ thanh toán. | Lấy từ trường currency_id.name của đối tượng. | Đơn vị tiền tệ (currency_id.name) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(ipc.executed_value_before_vat_amount or 0, digits=0)` | Cho biết giá trị thanh toán trước thuế. | Lấy từ trường executed_value_before_vat_amount của đối tượng. | Giá trị thanh toán trước thuế (executed_value_before_vat_amount) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(ipc.executed_value_vat_amount or 0, digits=0)` | Cho biết giá trị thanh toán sau thuế. | Lấy từ trường executed_value_vat_amount của, đối tượng. | Giá trị thanh toán sau thuế (executed_value_vat_amount) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(ipc.executed_value_after_vat_amount or 0, digits=0)` | Cho biết tổng giá trị thanh toán sau thuế. | Lấy giá trị từ trường executed_value_after_vat_amount. | Giá trị thanh toán sau thuế (executed_value_after_vat_amount) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(ipc.advance_recovery_amount or 0, digits=0)` | Cho biết số tiền thu hồi tạm ứng. | Lấy giá trị từ trường advance_recovery_amount. | Số tiền thu hồi tạm ứng (advance_recovery_amount) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(ipc.deduction_amount or 0, digits=0)` | Cho biết số tiền khấu trừ. | Lấy giá trị từ trường deduction_amount. | Số tiền khấu trừ (deduction_amount) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(ipc.retention_ids.filtered(lambda r: r.journal_id.id == v.id)[:1].planned_amount or 0, digits` | Cho biết số tiền giữ lại. | Lấy giá trị planned_amount từ bản ghi retention_ids có journal_id khớp với v.id. | Số tiền giữ lại (retention_ids.planned_amount) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(ipc.current_payment_amount or 0, digits=0)` | Cho biết số tiền thanh toán hiện tại. | Lấy giá trị từ trường current_payment_amount của đối tượng IPC. | Số tiền thanh toán hiện tại (current_payment_amount) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('executed` | Cho biết tổng số tiền thanh toán của đơn hàng. | Tính tổng giá trị executed của các bản ghi retention_ids thuộc đơn hàng purchase_order_id. | Tổng giá trị thực hiện (executed) của các bản ghi retention_ids thuộc đơn hàng purchase_order_id | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('executed` | Cho biết tổng số tiền thanh toán của đơn hàng. | Tính tổng giá trị executed của các bản ghi retention_ids thuộc đơn hàng purchase_order_id. | Tổng giá trị thực hiện (executed) của các bản ghi retention_ids thuộc đơn hàng purchase_order_id | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('executed` | Cho biết tổng số tiền thanh toán của đơn hàng. | Tính tổng giá trị executed của các bản ghi retention_ids thuộc đơn hàng purchase_order_id. | Tổng giá trị thực hiện (executed) của các bản ghi tích lũy (retention_ids) thuộc đơn hàng purchase_order_id | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('advance_` | Cho biết tổng số tiền thanh toán. | Tính tổng giá trị thanh toán từ các bản ghi IPC đã thanh toán. | Tổng giá trị thanh toán (purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('executed_value_before_vat_amount')) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('deductio` | Cho biết tổng số tiền thanh toán. | Tính tổng giá trị thanh toán từ các bản ghi IPC đã thanh toán. | Tổng giá trị thanh toán (purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('executed_value_vat_amount')) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(sum(data['_object_'].purchase_order_id.ipc_ids.filtered(lambda i: i.is_paid).retention_ids.fi` | Cho biết tổng số tiền thanh toán. | Tính tổng giá trị thanh toán từ các bản ghi IPC đã thanh toán. | Tổng giá trị thanh toán (purchase_order_id.ipc_ids.filtered(lambda r: r.is_paid).mapped('executed_value_after_vat_amount')) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang(sum(sheet.approved_amount if sheet.initial_advance else sheet.paid_amount for sheet in data['` | Cho biết tổng số tiền thanh toán. | Tính tổng giá trị thanh toán dựa trên loại hình thanh toán. | Tổng giá trị thanh toán (sheet.approved_amount if sheet.initial_advance else sheet.paid_amount) | [Code] |
| Thanh toán (đoán: ô gộp) | - | `data['_tools_'].formatLang((((sum(sheet.approved_amount if sheet.initial_advance else sheet.paid_amount for sheet in dat` | Cho biết đơn vị tiền tệ của thanh toán. | Lấy từ trường currency_id.name của đối tượng ipc. | Đơn vị tiền tệ (currency_id) | [Code] |
| ……, ngày …. tháng ….năm …. | - | `(data['_object_'].company_id.name or '').upper()` | Cho biết tên công ty. | Lấy từ trường name của công ty (company_id.name). | Tên công ty (company_id.name) | [Code] |
| ……, ngày …. tháng ….năm …. | - | `(data['_object_'].contractor_id.name or '').upper()` | Cho biết tên nhà thầu. | Lấy từ trường name của nhà thầu (contractor_id.name). | Tên nhà thầu (contractor_id.name) | [Code] |
| ……, ngày …. tháng ….năm …. | - | `(data['_object_'].company_id.name or '').upper()` | Cho biết tên công ty. | Lấy từ trường name của công ty (company_id.name). | Tên công ty (company_id.name) | [Code] |
| ……, ngày …. tháng ….năm …. | - | `(data['_object_'].contractor_id.name or '').upper()` | Cho biết tên nhà thầu. | Lấy tên nhà thầu và chuyển thành chữ hoa. | Tên nhà thầu (contractor_id.name) | [Code] |
| ……, ngày …. tháng ….năm …. | - | `(data['_object_'].company_id.name or '').upper()` | Cho biết tên công ty. | Lấy tên công ty và chuyển thành chữ hoa. | Tên công ty (company_id.name) | [Code] |
| ……, ngày …. tháng ….năm …. | - | `(data['_object_'].contractor_id.name or '').upper()` | Cho biết tên nhà thầu. | Lấy tên nhà thầu và chuyển thành chữ hoa. | Tên nhà thầu (contractor_id.name) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Stt / 1 | Nội dung / Tạm ứng | ĐVT | Giá trị tạm ứng,Thanh toán |
|---|---|---|---|
| 1. | Tạm ứng đợt 1 | VND | 10,000,000 |
| 2. | Thanh toán đợt 2 | VND | 20,000,000 |
| 3. | Tạm ứng đợt 3 | VND | 15,000,000 |

Kiểm tra phép tính:
10,000,000 + 20,000,000 = 30,000,000 (Số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột (cột 1) lấy từ đâu?
Lấy từ trường tên dự án (project_id.name). Nguồn: Tên dự án. Xem mục 7.

#### Cột (cột 1) lấy từ đâu?
Lấy từ trường tên dự án (project_id.name). Nguồn: Tên dự án. Xem mục 7.

#### Cột (cột 1) lấy từ đâu?
Lấy từ trường tên dự án (project_id.name). Nguồn: Tên dự án. Xem mục 7.

#### Cột (cột 1) lấy từ đâu?
Lấy từ trường gói thầu xây dựng (purchase_order_id.construction_package). Nguồn: Gói thầu xây dựng. Xem mục 7.

#### Cột (cột 1) lấy từ đâu?
Lấy mã số hợp đồng và ngày hợp đồng từ đơn mua hàng. Nếu không có ngày hợp đồng thì để trống. Nguồn: Số và ngày hợp đồng. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-?)?
Mẫu in đọc thẳng giá trị trên danh sách có thể gồm nhiều bản ghi (2 ô). Chứng từ có từ 2 bản ghi con trở lên (ví dụ nhiều nhân viên, nhiều dòng) thì in bị lỗi; không có bản ghi con thì ô để trống. Xem mục 13.

#### Vì sao báo cáo không có dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo thiếu dòng?
Báo cáo in theo chứng từ đang chọn và không có bộ lọc.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-? | Mẫu in đọc thẳng giá trị trên danh sách có thể gồm nhiều bản ghi (2 ô) | Chứng từ có từ 2 bản ghi con trở lên (ví dụ nhiều nhân viên, nhiều dòng) thì in bị lỗi; không có bản ghi con thì ô để trống | Cao | [Code] |

## 14. Xem thêm
- [Menu: Dự án & Thi công](../menus/du_an_thi_cong.md)
