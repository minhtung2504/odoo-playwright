---
title: Xuất/Nhập bút toán
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_account_report:action_print_export_journal_entries
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Xuất/Nhập bút toán

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Xuất/Nhập bút toán được sử dụng để trích xuất dữ liệu chi tiết của các bút toán kế toán từ hệ thống. Nhân viên kế toán sử dụng báo cáo này để đối soát dữ liệu và phục vụ việc lập báo cáo tài chính hoặc báo cáo quản trị. Dữ liệu được lấy từ các chứng từ bút toán trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì gộp vào một file, mỗi chứng từ một dòng/khối. Bố cục lấy từ file mẫu export_journal_entries_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- In từ mẫu chứng từ.
- Vòng lặp sinh dòng từ danh sách dòng của chứng từ, loại bỏ các dòng thuộc loại `line_section` và `line_note`, sắp xếp theo nhóm dòng, số tiền Nợ giảm dần và số tiền Có tăng dần.
- Các dòng con được lọc dựa trên điều kiện thuộc về danh sách dòng của chứng từ và không thuộc loại `line_section` hoặc `line_note`.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm tiêu đề và các hàng tiêu đề cột. Các cột được nhóm và gộp tiêu đề để hiển thị thông tin liên quan.

Phần thân của báo cáo bao gồm 24 cột dữ liệu. Các dòng được hiển thị dựa trên thứ tự chứng từ được chọn, trừ khi mẫu có quy định sắp xếp khác.

Các cột dữ liệu bao gồm:
- Nhóm thông tin chung: ID, Ngày hạch toán, Số hiệu, Tham chiếu.
- Nhóm thông tin hóa đơn: Ngày hóa đơn, Tài khoản, Tên tài khoản, Mã đối tác, Tên đối tác, Nhãn, Số sê-ri.
- Nhóm số liệu: Nợ, Có.
- Nhóm kế hoạch phân tích: Đơn vị kinh doanh, Kế hoạch kinh doanh, Phòng ban, Mục doanh thu, Mục chi phí.

Mẫu báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Line ID / id | - | `line.id` | Định danh dòng của bút toán. | Lấy giá trị từ trường line.id. | Định danh dòng (line.id) | [Code] |
| ID | - | `invoice.id` | Định danh bút toán. | Lấy giá trị từ trường invoice.id. | Định danh bút toán (invoice.id) | [Code] |
| Accounting Date | - | `invoice.invoice_date.strftime('%d/%m/%Y') if invoice.invoice_date else ''` | Ngày hạch toán. | Lấy giá trị từ trường invoice.invoice_date và định dạng thành dd/mm/yyyy nếu có. | Ngày hạch toán (invoice.invoice_date) | [Code] |
| Number | - | `invoice.name or ''` | Số của bút toán. | Lấy giá trị từ trường invoice.name. | Số của bút toán (invoice.name) | [Code] |
| Reference | - | `invoice.ref or ''` | Cho biết tham chiếu của bút toán. | Lấy giá trị từ trường tham chiếu. | Tham chiếu của bút toán (invoice.ref) | [Code] |
| Invoice/Bill Date / invoice_date | - | `line.invoice_date.strftime('%d/%m/%Y') if line.invoice_date else ''` | Cho biết ngày của hóa đơn hoặc chứng từ. | Lấy ngày từ trường ngày hóa đơn nếu có. | Ngày của hóa đơn hoặc chứng từ (line.invoice_date) | [Code] |
| Account / account_code | - | `line.account_id.code or ''` | Cho biết mã tài khoản. | Lấy mã từ trường tài khoản. | Mã tài khoản (line.account_id.code) | [Code] |
| Account Name | - | `line.account_id.name or ''` | Cho biết tên tài khoản. | Lấy tên từ trường tài khoản. | Tên tài khoản (line.account_id.name) | [Code] |
| Partner Ref. / partner_ref | - | `line.partner_id.ref or ''` | Cho biết mã tham chiếu của đối tác. | Lấy giá trị từ trường partner_ref của dòng. | Mã tham chiếu của đối tác (partner_id.ref) | [Code] |
| Partner / partner_name | - | `line.partner_id.name or ''` | Cho biết tên đối tác. | Lấy giá trị từ trường partner_name của dòng. | Tên đối tác (partner_id.name) | [Code] |
| Label / name | - | `line.name or ''` | Cho biết nhãn của dòng. | Lấy giá trị từ trường name của dòng. | Nhãn của dòng (name) | [Code] |
| Serial Number / serial_no | - | `line.serial_no or ''` | Cho biết số series. | Lấy giá trị từ trường serial_no của dòng. | Số series (serial_no) | [Code] |
| Debit / debit | - | `line.debit or 0` | Cho biết số tiền bên Nợ. | Lấy giá trị từ trường debit của dòng. | Số dư bên Nợ (line.debit) | [Code] |
| Credit / credit | - | `line.credit or 0` | Cho biết số tiền bên Có. | Lấy giá trị từ trường credit của dòng. | Số dư bên Có (line.credit) | [Code] |
| Business Units / analytic.business_unit_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('code')))` | Cho biết mã đơn vị kinh doanh. | Lọc các tài khoản phân tích theo kế hoạch đơn vị kinh doanh, lấy mã và nối bằng dấu -. | Mã đơn vị kinh doanh (analytic.business_unit_plan) | [Code] |
| Name Business Units | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('name')))` | Cho biết tên đơn vị kinh doanh. | Lọc các tài khoản phân tích theo kế hoạch đơn vị kinh doanh, lấy tên và nối bằng dấu /. | Tên đơn vị kinh doanh (analytic.business_unit_plan) | [Code] |
| Business Plans / analytic.project_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('code')))` | Cho biết mã kế hoạch kinh doanh. | Lấy mã từ kế hoạch kinh doanh và nối bằng dấu gạch ngang. | Mã kế hoạch kinh doanh (analytic.project_plan) | [Code] |
| Name Business Plans | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('name')))` | Cho biết tên kế hoạch kinh doanh. | Lấy tên từ kế hoạch kinh doanh và nối bằng dấu gạch đứng. | Tên kế hoạch kinh doanh (analytic.project_plan) | [Code] |
| Departments / analytic.department_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('code')))` | Cho biết mã phòng ban. | Lấy mã từ kế hoạch phòng ban và nối bằng dấu gạch ngang. | Mã phòng ban (analytic.department_plan) | [Code] |
| Name Departments | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('name')))` | Cho biết tên phòng ban. | Lấy tên từ kế hoạch phòng ban và nối bằng dấu gạch đứng. | Tên phòng ban (analytic.department_plan) | [Code] |
| Revenue Items / analytic.revenue_item_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('code')))` | Cho biết các mã mục doanh thu. | Lấy mã từ kế hoạch mục doanh thu của dòng bút toán và nối với nhau bằng dấu gạch ngang. | Mã mục doanh thu (analytic.revenue_item_plan) | [Code] |
| Name Revenue Items | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('name')))` | Cho biết tên các mục doanh thu. | Lấy tên từ kế hoạch mục doanh thu của dòng bút toán và nối với nhau bằng dấu gạch đứng. | Tên mục doanh thu (analytic.revenue_item_plan) | [Code] |
| Cost Items / analytic.cost_item_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.cost_item_plan']).mapped('code')))` | Cho biết các mã mục chi phí. | Lấy mã từ kế hoạch mục chi phí của dòng bút toán và nối với nhau bằng dấu gạch ngang. | Mã mục chi phí (analytic.cost_item_plan) | [Code] |
| Name Cost Items | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.cost_item_plan']).mapped('name')))` | Cho biết tên các mục chi phí. | Lấy tên từ kế hoạch mục chi phí của dòng bút toán và nối với nhau bằng dấu gạch đứng. | Tên mục chi phí (analytic.cost_item_plan) | [Code] |
| Line ID / id | - | `line.id` | Định danh dòng của bút toán. | Lấy giá trị ID của dòng. | ID dòng (line.id) | [Code] |
| ID | - | `invoice.id` | Định danh bút toán. | Lấy giá trị ID của bút toán. | ID bút toán (invoice.id) | [Code] |
| Accounting Date | - | `invoice.invoice_date.strftime('%d/%m/%Y') if invoice.invoice_date else ''` | Ngày hạch toán. | Định dạng ngày hạch toán thành dd/mm/yyyy nếu có giá trị. | Ngày hạch toán (invoice.invoice_date) | [Code] |
| Number | - | `invoice.name or ''` | Số của bút toán. | Lấy giá trị tên của bút toán. | Số của bút toán (invoice.name) | [Code] |
| Reference | - | `invoice.ref or ''` | Cho biết tham chiếu của hóa đơn. | Lấy giá trị từ trường tham chiếu (invoice.ref). | Tham chiếu (invoice.ref) | [Code] |
| Invoice/Bill Date / invoice_date | - | `line.invoice_date.strftime('%d/%m/%Y') if line.invoice_date else ''` | Ngày lập hóa đơn | Lấy ngày lập hóa đơn từ trường Ngày lập hóa đơn (invoice_date). Nếu không có ngày lập hóa đơn thì để trống. | Ngày lập hóa đơn (invoice_date) | [Code] |
| Account / account_code | - | `line.account_id.code or ''` | Cho biết mã tài khoản. | Lấy mã tài khoản (line.account_id.code). | Mã tài khoản (line.account_id.code) | [Code] |
| Account Name | - | `line.account_id.name or ''` | Cho biết tên tài khoản. | Lấy tên tài khoản (line.account_id.name). | Tên tài khoản (line.account_id.name) | [Code] |
| Partner Ref. / partner_ref | - | `line.partner_id.ref or ''` | Cho biết mã tham chiếu của đối tác. | Lấy giá trị từ trường partner_ref của dòng. | Mã tham chiếu của đối tác (partner_id.ref) | [Code] |
| Partner / partner_name | - | `line.partner_id.name or ''` | Cho biết tên đối tác. | Lấy giá trị từ trường partner_name của dòng. | Tên đối tác (partner_id.name) | [Code] |
| Label / name | - | `line.name or ''` | Cho biết nhãn của dòng. | Lấy giá trị từ trường name của dòng. | Nhãn của dòng (name) | [Code] |
| Serial Number / serial_no | - | `line.serial_no or ''` | Cho biết số series của dòng. | Lấy giá trị từ trường serial_no của dòng. | Số series của dòng (serial_no) | [Code] |
| Debit / debit | - | `line.debit or 0` | Số tiền ghi nợ. | Lấy giá trị từ trường debit của dòng bút toán. | Số dư nợ (line.debit) | [Code] |
| Credit / credit | - | `line.credit or 0` | Số tiền ghi có. | Lấy giá trị từ trường credit của dòng bút toán. | Số dư có (line.credit) | [Code] |
| Business Units / analytic.business_unit_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('code')))` | Mã đơn vị kinh doanh. | Lọc các mã từ kế hoạch đơn vị kinh doanh và nối bằng dấu gạch ngang. | Mã đơn vị kinh doanh (analytic.business_unit_plan) | [Code] |
| Name Business Units | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('name')))` | Tên đơn vị kinh doanh. | Lọc các tên từ kế hoạch đơn vị kinh doanh và nối bằng dấu gáp. | Tên đơn vị kinh doanh (analytic.business_unit_plan) | [Code] |
| Business Plans / analytic.project_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('code')))` | Cho biết mã kế hoạch kinh doanh. | Lấy mã từ kế hoạch kinh doanh và nối bằng dấu gạch ngang. | Mã kế hoạch kinh doanh (analytic.project_plan) | [Code] |
| Name Business Plans | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('name')))` | Cho biết tên kế hoạch kinh doanh. | Lấy tên từ kế hoạch kinh doanh và nối bằng dấu gạch đứng. | Tên kế hoạch kinh doanh (analytic.project_plan) | [Code] |
| Departments / analytic.department_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('code')))` | Cho biết mã phòng ban. | Lấy mã từ kế hoạch phòng ban và nối bằng dấu gạch ngang. | Mã phòng ban (analytic.department_plan) | [Code] |
| Name Departments | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('name')))` | Cho biết tên phòng ban. | Lấy tên từ kế hoạch phòng ban và nối bằng dấu gạch đứng. | Tên phòng ban (analytic.department_plan) | [Code] |
| Revenue Items / analytic.revenue_item_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('code')))` | Cho biết mã các mục doanh thu. | Lấy mã từ kế hoạch mục doanh thu của dòng bút toán và nối với nhau bằng dấu gạch ngang. | Mã các mục doanh thu (analytic.revenue_item_plan) | [Code] |
| Name Revenue Items | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('name')))` | Cho biết tên các mục doanh thu. | Lấy tên từ kế hoạch mục doanh thu của dòng bút toán và nối với nhau bằng dấu gạch đứng. | Tên các mục doanh thu (analytic.revenue_item_plan) | [Code] |
| Cost Items / analytic.cost_item_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.cost_item_plan']).mapped('code')))` | Cho biết mã các mục chi phí. | Lấy mã từ kế hoạch mục chi phí của dòng bút toán và nối với nhau bằng dấu gạch ngang. | Mã các mục chi phí (analytic.cost_item_plan) | [Code] |
| Name Cost Items | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.cost_item_plan']).mapped('name')))` | Cho biết tên các mục chi phí. | Lấy tên từ kế hoạch mục chi phí của dòng bút toán và nối với nhau bằng dấu gạch đứng. | Tên các mục chi phí (analytic.cost_item_plan) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo này hiển thị danh sách các bút toán với thông tin chi tiết về tài khoản, đối tác và các kế hoạch phân tích liên quan.

#### Các bộ lọc
*   Đầu kỳ: Lọc các bút toán phát sinh trước hoặc trong ngày bắt đầu.
*   Dòng phát sinh: Lọc các bút toán phát sinh trong khoảng thời gian được chọn.
*   Dòng tổng: Tổng hợp dữ liệu dựa trên các điều kiện lọc.
*   Cuối kỳ: Lọc các bút toán phát sinh sau ngày kết thúc.
*   Cột hiển thị: Hiển thị các cột dữ liệu dựa trên cấu hình báo cáo.

#### Bảng cột


#### So sánh cách xuất báo cáo
*   Xem trực tiếp trên màn hình: Hiển thị dữ liệu theo cấu hình cột của báo cáo.
*   In PDF: Hiển thị dữ liệu theo định dạng của mẫu báo cáo PDF.
*   Xuất Excel: Hiển thị dữ liệu theo định dạng của mẫu báo cáo Excel.

#### Ví dụ số liệu minh họa
| Line ID / id | ID | Accounting Date | Number | Reference | Invoice/Bill Date / invoice_date | Account / account_code | Account Name | Partner Ref. / partner_ref | Partner / partner_name | Label / name | Serial Number / serial_no | Debit / debit | Credit / credit | Business Units / analytic.business_unit_plan | Name Business Units | Business Plans / analytic.project_plan | Name Business Plans | Departments / analytic.department_plan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 101 | 01/01/2024 | INV/001 | REF-001 | 01/01/2024 | 1111 | Tiền mặt | P001 | Công ty A | Nhập hàng | 1000000 | 0 | 1111 | BU01 | Đơn vị 1 | PL01 | Kế hoạch 1 | DP01 |
| 2 | 102 | 02/01/2024 | INV/002 | REF-002 | 02/01/2024 | 1111 | Tiền mặt | P001 | Công ty A | Thanh toán | 0 | 500000 | 1111 | BU01 | Đơn vị 1 | PL01 | Kế hoạch 1 | DP01 |
| 3 | 103 | 03/01/2024 | INV/003 | REF-003 | 03/01/2024 | 1111 | Tiền mặt | P001 | Công ty A | Thuế | 200000 | 0 | 1111 | BU01 | Đơn vị 1 | PL01 | Kế hoạch 1 | DP01 |

Kiểm tra phép tính: 1000000 + 0 = 1000000 (Dòng 1)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Line ID / id lấy từ đâu?
Lấy giá trị từ trường line.id. Nguồn: Định danh dòng. Xem mục 7.

#### Cột ID lấy từ đâu?
Lấy giá trị từ trường invoice.id. Nguồn: Định danh bút toán. Xem mục 7.

#### Cột Accounting Date lấy từ đâu?
Lấy giá trị từ trường invoice.invoice_date và định dạng thành dd/mm/yyyy nếu có. Nguồn: Ngày hạch toán. Xem mục 7.

#### Cột Number lấy từ đâu?
Lấy giá trị từ trường invoice.name. Nguồn: Số của bút toán. Xem mục 7.

#### Cột Reference lấy từ đâu?
Lấy giá trị từ trường tham chiếu. Nguồn: Tham chiếu của bút toán. Xem mục 7.

#### Vì sao báo cáo thiếu dòng?
Báo cáo in theo chứng từ đang chọn khi không có bộ lọc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
