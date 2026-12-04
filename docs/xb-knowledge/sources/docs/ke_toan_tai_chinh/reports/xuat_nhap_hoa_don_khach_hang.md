---
title: Xuất/Nhập hóa đơn khách hàng
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_account_report:action_print_export_customer_invoice
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Xuất/Nhập hóa đơn khách hàng

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Xuất/Nhập hóa đơn khách hàng được sử dụng để trích xuất danh sách hóa đơn đã phát hành hoặc nhận từ khách hàng. Nhân viên kế toán sử dụng báo cáo này để đối soát dữ liệu và quản lý danh mục hóa đơn. Dữ liệu được lấy từ các chứng từ hóa đơn trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì gộp vào một file, mỗi chứng từ một dòng/khối. Bố cục lấy từ file mẫu export_customer_invoice_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   In từ chứng từ loại Hóa đơn.
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng dựa trên vòng lặp `line in invoice.line_ids.search([('id', 'in', invoice.line_ids.ids), ('display_type', 'not in', ['line_section', 'line_note'])], order='line_group, debit desc, credit')`.
*   Các dòng con được lọc bởi điều kiện `display_type` không nằm trong `line_section` và `line_note`.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm các hàng tiêu đề cột và các ô gộp.

Phần thân báo cáo được cấu tạo từ 21 cột dữ liệu. Các dòng dữ liệu được sắp xếp theo thứ tự chứng từ được chọn, trừ khi mẫu có quy định sắp xếp khác.

Các cột hiển thị bao gồm:
1. ID dòng
2. ID hóa đơn
3. Ngày kế toán
4. Tham chiếu
5. Số pháp lý
6. Số
7. Mã khách hàng
8. Khách hàng
9. Nhãn
10. Tài khoản
11. Tên tài khoản
12. Nợ
13. Có
14. Đơn vị kinh doanh
15. Tên đơn vị kinh doanh
16. Kế hoạch kinh doanh
17. Tên kế hoạch kinh doanh
18. Phòng ban
19. Tên phòng ban
20. Mục doanh thu
21. Tên mục doanh thu

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Line ID / id | - | `line.id` | Định danh dòng của hóa đơn. | Lấy giá trị từ trường ID của dòng. | ID của dòng (line.id) | [Code] |
| Invoice ID | - | `invoice.id` | Định danh hóa đơn. | Lấy giá trị từ trường ID của hóa đơn. | ID của hóa đơn (invoice.id) | [Code] |
| Accounting Date | - | `invoice.invoice_date.strftime('%d/%m/%Y') if invoice.invoice_date else ''` | Ngày hạch toán. | Lấy giá trị từ trường ngày hạch toán nếu có, định dạng ngày là d/m/yyyy. | Ngày hạch toán (invoice.invoice_date) | [Code] |
| Reference | - | `invoice.name or ''` | Số tham chiếu của hóa đơn. | Lấy giá trị từ trường tên hóa đơn. | Số tham chiếu (invoice.name) | [Code] |
| Legal Number | - | `invoice.serial_no or ''` | [?] | [?] | [?] | [?] |
| Number | - | `invoice.ref or ''` | [?] | [?] | [?] | [?] |
| Customer Ref. / partner_ref | - | `line.partner_id.ref or ''` | [?] | [?] | [?] | [?] |
| Customer / partner_name | - | `invoice.partner_id.name or ''` | [?] | [?] | [?] | [?] |
| Label / name | - | `line.name or ''` | Tên của dòng bút toán. | Lấy giá trị từ trường name của dòng bút toán. | Tên của dòng bút toán (line.name) | [Code] |
| Account / account_code | - | `line.account_id.code or ''` | Mã tài khoản. | Lấy giá trị từ trường code của tài khoản liên kết với dòng bút toán. | Mã tài khoản (line.account_id.code) | [Code] |
| Account Name | - | `line.account_id.name or ''` | Tên tài khoản. | Lấy giá trị từ trường name của tài khoản liên kết với dòng bút toán. | Tên tài khoản (line.account_id.name) | [Code] |
| Debit / debit | - | `line.debit or 0` | Số tiền bên Nợ. | Lấy giá trị từ trường debit của dòng bút toán, nếu không có giá trị thì mặc định là 0. | Số tiền bên Nợ (line.debit) | [Code] |
| Credit / credit | - | `line.credit or 0` | [?] | [?] | [?] | [?] |
| Business Units / analytic.business_unit_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('code')))` | Hiển thị mã đơn vị kinh doanh thuộc kế hoạch kinh doanh của các dòng hóa đơn. | [?] | Mã đơn vị kinh doanh (analytic.business_unit_plan) | [Code] |
| Name Business Units | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('name')))` | Tên đơn vị kinh doanh | Hệ thống lấy tên từ kế hoạch đơn vị kinh doanh thuộc loại analytic.business_unit_plan. Các tên được nối với nhau bằng dấu gạch đứng. | Tên đơn vị kinh doanh (Name Business Units) | [Code] |
| Business Plans / analytic.project_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('code')))` | [?] | [?] | [?] | [?] |
| Name Business Plans | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('name')))` | Tên kế hoạch kinh doanh | Hệ thống lấy tên của các tài khoản phân tích từ kế hoạch kinh doanh (analytic.project_plan) và nối lại bằng dấu gạch đứng. | Tên kế hoạch kinh doanh (Name Business Plans) | [Code] |
| Departments / analytic.department_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('code')))` | [?] | [?] | [?] | [?] |
| Name Departments | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('name')))` | [?] | [?] | [?] | [?] |
| Revenue Items / analytic.revenue_item_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('code')))` | Hiển thị danh sách mã tài khoản phân tích cho mặt hàng doanh thu | Hệ thống lấy mã tài khoản phân tích từ danh sách các mặt hàng doanh thu được gán cho dòng hóa đơn. Giá trị này được nối thành chuỗi bằng dấu gạch ngang. | Mã tài khoản phân tích cho mặt hàng doanh thu (analytic.revenue_item_plan) | [Code] |
| Name Revenue Items | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('name')))` | Tên các hạng mục doanh thu. | Lấy tên từ danh sách tài khoản phân tích theo kế hoạch doanh thu. Kết nối các giá trị bằng dấu gạch đứng. | Tên các hạng mục doanh thu (analytic.revenue_item_plan) | [Code] |
| Line ID / id | - | `line.id` | Định danh dòng. | Lấy ID của dòng. | ID của dòng (line.id) | [Code] |
| Invoice ID | - | `invoice.id` | Định danh hóa đơn. | Lấy ID của hóa đơn. | ID của hóa đơn (invoice.id) | [Code] |
| Accounting Date | - | `invoice.invoice_date.strftime('%d/%m/%Y') if invoice.invoice_date else ''` | Ngày hạch toán. | Lấy ngày hạch toán từ hóa đơn. Nếu không có ngày thì để trống. | Ngày hạch toán (invoice.invoice_date) | [Code] |
| Reference | - | `invoice.name or ''` | Số tham chiếu của hóa đơn | Lấy từ trường Tên hóa đơn | Số tham chiếu (Reference) | [Code] |
| Legal Number | - | `invoice.serial_no or ''` | [?] | [?] | [?] | [?] |
| Number | - | `invoice.ref or ''` | [?] | [?] | [?] | [?] |
| Customer Ref. / partner_ref | - | `line.partner_id.ref or ''` | [?] | [?] | [?] | [?] |
| Customer / partner_name | - | `invoice.partner_id.name or ''` | Tên khách hàng | Lấy từ trường Tên khách hàng trên hóa đơn. | Tên khách hàng (Customer / partner_name) | [Code] |
| Label / name | - | `line.name or ''` | Tên sản phẩm hoặc dịch vụ | Lấy từ trường Tên sản phẩm hoặc dịch vụ trên dòng hóa đơn. | Tên sản phẩm hoặc dịch vụ (line.name) | [Code] |
| Account / account_code | - | `line.account_id.code or ''` | Mã tài khoản kế toán của dòng hóa đơn | Lấy từ trường Mã tài khoản trên loại tài khoản của dòng hóa đơn | Mã tài khoản (account_code) | [Code] |
| Account Name | - | `line.account_id.name or ''` | [?] | [?] | [?] | [?] |
| Debit / debit | - | `line.debit or 0` | Số tiền ghi nợ. | Lấy giá trị từ trường debit của dòng bút toán. Nếu không có giá trị thì lấy 0. | Số dư nợ (line.debit) | [Code] |
| Credit / credit | - | `line.credit or 0` | Số tiền ghi có. | Lấy giá trị từ trường credit của dòng bút toán. Nếu không có giá trị thì lấy 0. | Số dư có (line.credit) | [Code] |
| Business Units / analytic.business_unit_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('code')))` | Mã đơn vị kinh doanh. | Lấy mã từ kế hoạch đơn vị kinh doanh của dòng bút toán, lọc bỏ giá trị trống và nối bằng dấu gạch ngang. | Mã đơn vị kinh doanh (analytic.business_unit_plan) | [Code] |
| Name Business Units | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('name')))` | Tên đơn vị kinh doanh. | Lấy tên từ kế hoạch đơn vị kinh doanh của dòng bút toán, lọc bỏ giá trị trống và nối bằng dấu gạch đứng. | Tên đơn vị kinh doanh (analytic.business_unit_plan) | [Code] |
| Business Plans / analytic.project_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('code')))` | [?] | [?] | [?] | [?] |
| Name Business Plans | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('name')))` | Tên kế hoạch kinh doanh | Hệ thống lấy danh sách tên kế hoạch kinh doanh từ các tài khoản phân tích có trong dòng hóa đơn. Kết quả hiển thị dưới dạng chuỗi nối tiếp nhau bằng dấu gạch đứng. | Tên kế hoạch kinh doanh (Name Business Plans) | [Code] |
| Departments / analytic.department_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('code')))` | [?] | [?] | [?] | [?] |
| Name Departments | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('name')))` | [?] | [?] | [?] | [?] |
| Revenue Items / analytic.revenue_item_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('code')))` | Cho biết mã các hạng mục doanh thu. | Lấy mã từ kế hoạch hạng mục doanh thu và nối bằng dấu gạch ngang. | Mã các hạng mục doanh thu (analytic.revenue_item_plan) | [Code] |
| Name Revenue Items | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('name')))` | Cho biết tên các hạng mục doanh thu. | Lấy tên từ kế hoạch hạng mục doanh thu và nối bằng dấu gạch đứng. | Tên các hạng mục doanh thu (analytic.revenue_item_plan) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo này hiển thị danh sách các dòng hóa đơn khách hàng kèm theo thông tin tài khoản và các kế hoạch phân tích liên quan.

#### Cấu trúc báo cáo
Báo cáo bao gồm các thông tin sau:
- Định danh: Bao gồm ID dòng, ID hóa đơn, ngày hạch toán và số tham chiếu.
- Thông tin dòng: Tên dòng bút toán, mã tài khoản và tên tài khoản.
- Số tiền: Số tiền bên Nợ và Số tiền bên Có.
- Đơn vị kinh doanh: Mã và tên đơn vị kinh doanh thuộc kế hoạch kinh doanh.
- Kế hoạch kinh doanh: Mã và tên kế hoạch kinh doanh.
- Phòng ban: Mã và tên phòng ban.
- Mặt hàng doanh thu: Danh sách mã tài khoản phân tích cho mặt hàng doanh thu.

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo.

| Line ID / id | Invoice ID | Accounting Date | Reference | Label / name | Account / account_code | Account Name | Debit / debit | Credit / credit | Business Units / analytic.business_unit_plan | Name Business Units |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 100 | 01/01/2024 | INV/001 | Dịch vụ A | 111 | Tiền mặt | 1000 | 0 | UNIT-01 | Đơn vị 01 |
| 2 | 100 | 01/01/2024 | INV/001 | Dịch vụ B | 111 | Tiền mặt | 0 | 2000 | UNIT-01 | Đơn vị 01 |

Kiểm tra phép tính: 1000 + 2000 = 3000 (Số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Line ID / id lấy từ đâu?
Lấy giá trị từ trường ID của dòng. Nguồn: ID của dòng. Xem mục 7.

#### Cột Invoice ID lấy từ đâu?
Lấy giá trị từ trường ID của hóa đơn. Nguồn: ID của hóa đơn. Xem mục 7.

#### Cột Accounting Date lấy từ đâu?
Lấy giá trị từ trường ngày hạch toán nếu có, định dạng ngày là d/m/yyyy. Nguồn: Ngày hạch toán. Xem mục 7.

#### Cột Reference lấy từ đâu?
Lấy giá trị từ trường tên hóa đơn. Nguồn: Số tham chiếu. Xem mục 7.

#### Cột Label / name lấy từ đâu?
Lấy giá trị từ trường name của dòng bút toán. Nguồn: Tên của dòng bút toán. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
