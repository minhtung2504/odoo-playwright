---
title: Xuất/Nhập bút toán
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_account_report:action_print_export_journal_entries
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Xuất/Nhập bút toán

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Xuất/Nhập bút toán được sử dụng để trích xuất dữ liệu chi tiết các dòng bút toán từ hệ thống. Nhân viên kế toán sử dụng báo cáo này để đối soát dữ liệu và phục vụ việc kiểm tra các nghiệp vụ phát sinh. Báo cáo lấy số liệu từ các chứng từ Bút toán.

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
- Vòng lặp sinh dòng từ danh sách các dòng của chứng từ được chọn, loại bỏ các dòng thuộc loại `line_section` và `line_note`, sắp xếp theo nhóm dòng, số tiền Nợ giảm dần và số tiền Có tăng dần.
- Các dòng con được lọc dựa trên điều kiện `display_type` không nằm trong danh sách `line_section` và `line_note`.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm tiêu đề và các hàng tiêu đề cột. Các cột được nhóm theo các tiêu đề gộp để phân loại thông tin.

Phần thân của báo cáo bao gồm 24 cột dữ liệu. Các dòng dữ liệu được sắp xếp theo thứ tự chứng từ được chọn, trừ khi mẫu có quy định sắp xếp khác.

Các cột dữ liệu bao gồm:
- Nhóm thông tin chung: ID, Ngày hạch toán, Số hiệu, Tham chiếu, Ngày hóa đơn/biên lai.
- Nhóm tài khoản và đối tác: Tài khoản, Tên tài khoản, Mã đối tác, Tên đối tác.
- Nhóm chi tiết dòng: Nhãn, Số series.
- Nhóm số tiền: Nợ, Có.
- Nhóm kế hoạch phân tích: Đơn vị kinh doanh, Kế hoạch kinh doanh, Phòng ban, Mục doanh thu, Mục chi phí.

Các nhóm tiêu đề gộp bao gồm:
- Thông tin chung
- Tài khoản và đối tác
- Chi tiết dòng
- Số tiền
- Kế hoạch phân tích

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Line ID / id | - | `line.id` | Định danh dòng của bút toán. | Lấy giá trị từ trường line.id. | Định danh dòng (line.id) | [Code] |
| ID | - | `invoice.id` | Định danh bút toán. | Lấy giá trị từ trường invoice.id. | Định danh bút toán (invoice.id) | [Code] |
| Accounting Date | - | `invoice.invoice_date.strftime('%d/%m/%Y') if invoice.invoice_date else ''` | Ngày hạch toán. | Lấy giá trị từ trường invoice.invoice_date và định dạng thành dd/mm/yyyy nếu có. | Ngày hạch toán (invoice.invoice_date) | [Code] |
| Number | - | `invoice.name or ''` | Số của bút toán. | Lấy giá trị từ trường invoice.name. | Số của bút toán (invoice.name) | [Code] |
| Reference | - | `invoice.ref or ''` | Cho biết tham chiếu của hóa đơn. | Lấy giá trị từ trường tham chiếu. | Tham chiếu của hóa đơn (invoice.ref) | [Code] |
| Invoice/Bill Date / invoice_date | - | `line.invoice_date.strftime('%d/%m/%Y') if line.invoice_date else ''` | Cho biết ngày hóa đơn. | Lấy ngày hóa đơn nếu có, định dạng ngày là %d/%m/%Y. | Ngày hóa đơn (line.invoice_date) | [Code] |
| Account / account_code | - | `line.account_id.code or ''` | Cho biết mã tài khoản. | Lấy mã tài khoản từ trường mã tài khoản. | Mã tài khoản (line.account_id.code) | [Code] |
| Account Name | - | `line.account_id.name or ''` | Cho biết tên tài khoản. | Lấy tên tài khoản từ trường tên tài khoản. | Tên tài khoản (line.account_id.name) | [Code] |
| Partner Ref. / partner_ref | - | `line.partner_id.ref or ''` | Cho biết mã tham chiếu của đối tác. | Lấy giá trị từ trường partner_ref của dòng. | Mã tham chiếu của đối tác (partner_id.ref) | [Code] |
| Partner / partner_name | - | `line.partner_id.name or ''` | Cho biết tên đối tác. | Lấy giá trị từ trường partner_name của dòng. | Tên đối tác (partner_id.name) | [Code] |
| Label / name | - | `line.name or ''` | Cho biết nhãn của dòng. | Lấy giá trị từ trường name của dòng. | Nhãn của dòng (name) | [Code] |
| Serial Number / serial_no | - | `line.serial_no or ''` | Cho biết số series. | Lấy giá trị từ trường serial_no của dòng. | Số series (serial_no) | [Code] |
| Debit / debit | - | `line.debit or 0` | Số dư bên Nợ của dòng bút toán. | Lấy giá trị từ trường debit của dòng bút toán, nếu không có giá trị thì mặc định là 0. | Số dư bên Nợ (line.debit) | [Code] |
| Credit / credit | - | `line.credit or 0` | Số dư bên Có của dòng bút toán. | Lấy giá trị từ trường credit của dòng bút toán, nếu không có giá trị thì mặc định là 0. | Số dư bên Có (line.credit) | [Code] |
| Business Units / analytic.business_unit_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('code')))` | Mã đơn vị kinh doanh. | Lấy mã từ kế hoạch đơn vị kinh doanh, lọc bỏ giá trị rỗng và nối bằng dấu gạch ngang. | Mã đơn vị kinh doanh (analytic.business_unit_plan) | [Code] |
| Name Business Units | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('name')))` | Tên đơn vị kinh doanh. | Lấy tên từ kế hoạch đơn vị kinh doanh, lọc bỏ giá trị rỗng và nối bằng dấu gạch đứng. | Tên đơn vị kinh doanh (analytic.business_unit_plan) | [Code] |
| Business Plans / analytic.project_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('code')))` | Cho biết mã kế hoạch kinh doanh. | Lấy mã từ kế hoạch kinh doanh và nối bằng dấu gạch ngang. | Mã kế hoạch kinh doanh (analytic.project_plan) | [Code] |
| Name Business Plans | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('name')))` | Cho biết tên kế hoạch kinh doanh. | Lấy tên từ kế hoạch kinh doanh và nối bằng dấu gạch đứng. | Tên kế hoạch kinh doanh (analytic.project_plan) | [Code] |
| Departments / analytic.department_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('code')))` | Cho biết mã phòng ban. | Lấy mã từ phòng ban và nối bằng dấu gạch ngang. | Mã phòng ban (analytic.department_plan) | [Code] |
| Name Departments | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('name')))` | Cho biết tên phòng ban. | Lấy tên từ phòng ban và nối bằng dấu gạch đứng. | Tên phòng ban (analytic.department_plan) | [Code] |
| Revenue Items / analytic.revenue_item_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('code')))` | Cho biết các mã mục doanh thu. | Lấy mã từ kế hoạch mục doanh thu của dòng bút toán và nối bằng dấu gạch ngang. | Mã mục doanh thu (analytic.revenue_item_plan) | [Code] |
| Name Revenue Items | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('name')))` | Cho biết tên các mục doanh thu. | Lấy tên từ kế hoạch mục doanh thu của dòng bút toán và nối bằng dấu gạch đứng. | Tên mục doanh thu (analytic.revenue_item_plan) | [Code] |
| Cost Items / analytic.cost_item_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.cost_item_plan']).mapped('code')))` | Cho biết các mã mục chi phí. | Lấy mã từ kế hoạch mục chi phí của dòng bút toán và nối bằng dấu gạch ngang. | Mã mục chi phí (analytic.cost_item_plan) | [Code] |
| Name Cost Items | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.cost_item_plan']).mapped('name')))` | Cho biết tên các mục chi phí. | Lấy tên từ kế hoạch mục chi phí của dòng bút toán và nối bằng dấu gạch đứng. | Tên mục chi phí (analytic.cost_item_plan) | [Code] |
| Line ID / id | - | `line.id` | Định danh dòng của bút toán. | Lấy giá trị ID của dòng. | ID dòng (line.id) | [Code] |
| ID | - | `invoice.id` | Định danh bút toán. | Lấy giá trị ID của bút toán. | ID bút toán (invoice.id) | [Code] |
| Accounting Date | - | `invoice.invoice_date.strftime('%d/%m/%Y') if invoice.invoice_date else ''` | Ngày hạch toán. | Định dạng ngày hạch toán thành dd/mm/yyyy nếu có giá trị. | Ngày hạch toán (invoice.invoice_date) | [Code] |
| Number | - | `invoice.name or ''` | Số của bút toán. | Lấy giá trị tên của bút toán. | Số bút toán (invoice.name) | [Code] |
| Reference | - | `invoice.ref or ''` | Cho biết tham chiếu của hóa đơn. | Lấy giá trị từ trường tham chiếu (invoice.ref). | Tham chiếu của hóa đơn (invoice.ref) | [Code] |
| Invoice/Bill Date / invoice_date | - | `line.invoice_date.strftime('%d/%m/%Y') if line.invoice_date else ''` | Cho biết ngày hóa đơn. | Định dạng ngày từ trường ngày hóa đơn (line.invoice_date) thành %d/%m/%Y nếu có. | Ngày hóa đơn (line.invoice_date) | [Code] |
| Account / account_code | - | `line.account_id.code or ''` | Cho biết mã tài khoản. | Lấy giá trị từ trường mã tài khoản (line.account_id.code). | Mã tài khoản (line.account_id.code) | [Code] |
| Account Name | - | `line.account_id.name or ''` | Cho biết tên tài khoản. | Lấy giá trị từ trường tên tài khoản (line.account_id.name). | Tên tài khoản (line.account_id.name) | [Code] |
| Partner Ref. / partner_ref | - | `line.partner_id.ref or ''` | Cho biết mã tham chiếu của đối tác. | Lấy giá trị từ trường partner_ref của dòng. | Mã tham chiếu của đối tác (partner_id.ref) | [Code] |
| Partner / partner_name | - | `line.partner_id.name or ''` | Cho biết tên đối tác. | Lấy giá trị từ trường partner_name của dòng. | Tên đối tác (partner_id.name) | [Code] |
| Label / name | - | `line.name or ''` | Cho biết nhãn của dòng. | Lấy giá trị từ trường name của dòng. | Nhãn của dòng (name) | [Code] |
| Serial Number / serial_no | - | `line.serial_no or ''` | Cho biết số series của dòng. | Lấy giá trị từ trường serial_no của dòng. | Số series của dòng (serial_no) | [Code] |
| Debit / debit | - | `line.debit or 0` | Số tiền bên Nợ của bút toán. | Lấy giá trị từ trường debit của dòng bút toán, nếu không có giá trị thì mặc định là 0. | Số dư bên Nợ (line.debit) | [Code] |
| Credit / credit | - | `line.credit or 0` | Số tiền bên Có của bút toán. | Lấy giá trị từ trường credit của dòng bút toán, nếu không có giá trị thì mặc định là 0. | Số dư bên Có (line.credit) | [Code] |
| Business Units / analytic.business_unit_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('code')))` | Mã đơn vị kinh doanh. | Lấy danh sách mã từ kế hoạch đơn vị kinh doanh, lọc bỏ các giá trị trống và nối bằng dấu gạch ngang. | Mã đơn vị kinh doanh (analytic.business_unit_plan) | [Code] |
| Name Business Units | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('name')))` | Tên đơn vị kinh doanh. | Lấy danh sách tên từ kế hoạch đơn vị kinh doanh, lọc bỏ các giá trị trống và nối bằng dấu gạch đứng. | Tên đơn vị kinh doanh (analytic.business_unit_plan) | [Code] |
| Business Plans / analytic.project_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('code')))` | Cho biết mã kế hoạch kinh doanh. | Lấy mã từ kế hoạch kinh doanh và nối với nhau bằng dấu gạch ngang. | Mã kế hoạch kinh doanh (analytic.project_plan) | [Code] |
| Name Business Plans | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('name')))` | Cho biết tên kế hoạch kinh doanh. | Lấy tên từ kế hoạch kinh doanh và nối với nhau bằng dấu gạch đứng. | Tên kế hoạch kinh doanh (analytic.project_plan) | [Code] |
| Departments / analytic.department_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('code')))` | Cho biết mã phòng ban. | Lấy mã từ phòng ban và nối với nhau bằng dấu gạch ngang. | Mã phòng ban (analytic.department_plan) | [Code] |
| Name Departments | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('name')))` | Cho biết tên phòng ban. | Lấy tên từ phòng ban và nối với nhau bằng dấu gạch đứng. | Tên phòng ban (analytic.department_plan) | [Code] |
| Revenue Items / analytic.revenue_item_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('code')))` | Cho biết mã các khoản mục doanh thu. | Lấy mã từ kế hoạch khoản mục doanh thu của dòng bút toán và nối bằng dấu gạch ngang. | Mã các khoản mục doanh thu (analytic.revenue_item_plan) | [Code] |
| Name Revenue Items | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('name')))` | Cho biết tên các khoản mục doanh thu. | Lấy tên từ kế hoạch khoản mục doanh thu của dòng bút toán và nối bằng dấu gạch đứng. | Tên các khoản mục doanh thu (analytic.revenue_item_plan) | [Code] |
| Cost Items / analytic.cost_item_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.cost_item_plan']).mapped('code')))` | Cho biết mã các khoản mục chi phí. | Lấy mã từ kế hoạch khoản mục chi phí của dòng bút toán và nối bằng dấu gạch ngang. | Mã các khoản mục chi phí (analytic.cost_item_plan) | [Code] |
| Name Cost Items | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.cost_item_plan']).mapped('name')))` | Cho biết tên các khoản mục chi phí. | [?] | Tên các khoản mục chi phí (analytic.cost_item_plan) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo này cho phép xem và trích xuất danh sách các bút toán đã hạch toán trong hệ thống.

#### Các bộ lọc
*   Đầu kỳ: Giới hạn dữ liệu từ một thời điểm cụ thể trong quá khứ đến trước thời điểm hiện tại.
*   Dòng phát sinh: Lọc các bút toán phát sinh trong một khoảng thời gian hoặc theo các điều kiện cụ thể.
*   Dòng tổng: Tổng hợp dữ liệu theo các tiêu chí lựa chọn.
*   Cuối kỳ: Giới hạn dữ liệu từ thời điểm hiện tại đến một thời điểm trong tương lai.
*   Cột hiển thị: Các cột dữ liệu sẽ xuất hiện trong báo cáo dựa trên cấu hình chọn lựa.

#### Bảng cột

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
Lấy giá trị từ trường tham chiếu. Nguồn: Tham chiếu của hóa đơn. Xem mục 7.

#### Vì sao báo cáo thiếu dòng?
Báo cáo hiển thị theo chứng từ đang chọn khi không có bộ lọc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
