---
title: Xuất/Nhập hóa đơn khách hàng
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_account_report:action_print_export_customer_invoice
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Xuất/Nhập hóa đơn khách hàng

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Xuất/Nhập hóa đơn khách hàng được sử dụng để trích xuất danh sách hóa đơn đã phát hành hoặc nhận từ khách hàng. Nhân viên kế toán sử dụng báo cáo này để đối soát dữ liệu và quản lý danh mục hóa đơn. Dữ liệu báo cáo được lấy từ các chứng từ hóa đơn trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì gộp vào một file, mỗi chứng từ một dòng/khối. Bố cục lấy từ file mẫu export_customer_invoice_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   In từ chứng từ loại Hóa đơn/Chứng từ kế toán.
*   Mỗi chứng từ được chọn ra các dòng từ danh sách dòng của chứng từ đó, loại bỏ các dòng thuộc loại Đoạn và Ghi chú.
*   Dòng con được lọc theo thứ tự nhóm dòng, sau đó đến số tiền Nợ giảm dần và số tiền Có giảm dần.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm các hàng tiêu đề cột và các ô gộp.

Phần thân báo cáo được sinh từ vòng lặp các dòng chi tiết của hóa đơn. Báo cáo hiển thị 21 cột dữ liệu bao gồm:
- Nhóm thông tin định danh: ID dòng, ID hóa đơn, Ngày kế toán, Tham chiếu, Số pháp lý, Số.
- Nhóm thông tin khách hàng: Mã khách hàng, Tên khách hàng.
- Nhóm thông tin chi tiết: Nhãn, Tài khoản, Tên tài khoản, Nợ, Có.
- Nhóm thông tin phân tích: Đơn vị kinh doanh, Tên đơn vị kinh doanh, Kế hoạch kinh doanh, Tên kế hoạch kinh doanh, Phòng ban, Tên phòng ban, Mục doanh thu, Tên mục doanh thu.

Thứ tự dòng hiển thị dựa trên thứ tự chứng từ được chọn, sắp xếp theo nhóm dòng, sau đó là số tiền Nợ giảm dần và số tiền Có giảm dần.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Line ID / id | - | `line.id` | [?] | [?] | [?] | [?] |
| Invoice ID | - | `invoice.id` | [?] | [?] | [?] | [?] |
| Accounting Date | - | `invoice.invoice_date.strftime('%d/%m/%Y') if invoice.invoice_date else ''` | Ngày lập hóa đơn | Lấy ngày từ trường Ngày hóa đơn của hóa đơn. | Ngày hóa đơn (invoice_date) | [Code] |
| Reference | - | `invoice.name or ''` | Số tham chiếu của hóa đơn | Lấy từ trường Tên hóa đơn | Số tham chiếu (Reference) | [Code] |
| Legal Number | - | `invoice.serial_no or ''` | [?] | [?] | [?] | [?] |
| Number | - | `invoice.ref or ''` | [?] | [?] | [?] | [?] |
| Customer Ref. / partner_ref | - | `line.partner_id.ref or ''` | [?] | [?] | [?] | [?] |
| Customer / partner_name | - | `invoice.partner_id.name or ''` | Tên khách hàng | Lấy từ trường Tên khách hàng trên hóa đơn. | Tên khách hàng (Customer / partner_name) | [Code] |
| Label / name | - | `line.name or ''` | Tên của dòng bút toán. | Lấy giá trị từ trường name của dòng bút toán. | Tên của dòng bút toán (line.name) | [Code] |
| Account / account_code | - | `line.account_id.code or ''` | Mã tài khoản. | Lấy giá trị từ trường code của tài khoản gắn với dòng bút toán. | Mã tài khoản (line.account_id.code) | [Code] |
| Account Name | - | `line.account_id.name or ''` | Tên tài khoản. | Lấy giá trị từ trường name của tài khoản gắn với dòng bút toán. | Tên tài khoản (line.account_id.name) | [Code] |
| Debit / debit | - | `line.debit or 0` | Số tiền bên Nợ. | Lấy giá trị từ trường debit của dòng bút toán, nếu không có giá trị thì mặc định là 0. | Số tiền bên Nợ (line.debit) | [Code] |
| Credit / credit | - | `line.credit or 0` | [?] | [?] | [?] | [?] |
| Business Units / analytic.business_unit_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('code')))` | Hiển thị mã đơn vị kinh doanh thuộc kế hoạch kinh doanh của hóa đơn. | [?] | Mã đơn vị kinh doanh (analytic.business_unit_plan) | [Code] |
| Name Business Units | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('name')))` | Tên đơn vị kinh doanh | Hệ thống lấy tên từ kế hoạch đơn vị kinh doanh thuộc loại analytic.business_unit_plan. Các tên được nối với nhau bằng dấu gạch đứng. | Tên đơn vị kinh doanh (Name Business Units) | [Code] |
| Business Plans / analytic.project_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('code')))` | [?] | [?] | [?] | [?] |
| Name Business Plans | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('name')))` | Tên của các kế hoạch kinh doanh. | Lấy tên từ các tài khoản phân tích theo kế hoạch kinh doanh và nối bằng ký tự /. | Tên của kế hoạch kinh doanh (analytic.project_plan) | [Code] |
| Departments / analytic.department_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('code')))` | Mã của các phòng ban. | Lấy mã từ các tài khoản phân tích theo phòng ban và nối bằng ký tự -. | Mã của các phòng ban (analytic.department_plan) | [Code] |
| Name Departments | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('name')))` | Tên của các phòng ban. | Lấy tên từ các tài khoản phân tích theo phòng ban vàôn bằng ký tự /. | Tên của các phòng ban (analytic.department_plan) | [Code] |
| Revenue Items / analytic.revenue_item_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('code')))` | Mã của các mặt hàng doanh thu. | Lấy mã từ các tài khoản phân tích theo mặt hàng doanh thu và nối bằng ký tự -. | Mã của các mặt hàng doanh thu (analytic.revenue_item_plan) | [Code] |
| Name Revenue Items | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('name')))` | Tên các hạng mục doanh thu. | Lấy tên từ danh sách tài khoản phân tích theo kế hoạch doanh thu. Kết nối các giá trị bằng dấu gạch đứng. | Tên các hạng mục doanh thu (analytic.revenue_item_plan) | [Code] |
| Line ID / id | - | `line.id` | Định danh của dòng. | Lấy ID của dòng. | ID của dòng (line.id) | [Code] |
| Invoice ID | - | `invoice.id` | Định danh của hóa đơn. | Lấy ID của hóa đơn. | ID của hóa đơn (invoice.id) | [Code] |
| Accounting Date | - | `invoice.invoice_date.strftime('%d/%m/%Y') if invoice.invoice_date else ''` | Ngày hạch toán. | Lấy ngày hạch toán từ hóa đơn. Định dạng ngày là d/m/yyyy. | Ngày hạch toán (invoice.invoice_date) | [Code] |
| Reference | - | `invoice.name or ''` | Số tham chiếu của hóa đơn | Lấy từ trường Tên hóa đơn | Số tham chiếu (Reference) | [Code] |
| Legal Number | - | `invoice.serial_no or ''` | [?] | [?] | [?] | [?] |
| Number | - | `invoice.ref or ''` | [?] | [?] | [?] | [?] |
| Customer Ref. / partner_ref | - | `line.partner_id.ref or ''` | [?] | [?] | [?] | [?] |
| Customer / partner_name | - | `invoice.partner_id.name or ''` | Tên khách hàng | Lấy từ trường Tên khách hàng trên hóa đơn. | Tên khách hàng (Customer / partner_name) | [Code] |
| Label / name | - | `line.name or ''` | Tên sản phẩm hoặc dịch vụ | Lấy từ trường Tên sản phẩm hoặc dịch vụ trên dòng hóa đơn. | Tên sản phẩm hoặc dịch vụ (line.name) | [Code] |
| Account / account_code | - | `line.account_id.code or ''` | Mã tài khoản kế toán của dòng hóa đơn | Lấy từ mã tài khoản của tài khoản kế toán được chọn cho dòng hóa đơn | Mã tài khoản kế toán (account_code) | [Code] |
| Account Name | - | `line.account_id.name or ''` | [?] | [?] | [?] | [?] |
| Debit / debit | - | `line.debit or 0` | Số tiền ghi nợ. | Lấy giá trị từ trường debit của dòng bút toán. Nếu không có giá trị thì lấy 0. | Số dư nợ (line.debit) | [Code] |
| Credit / credit | - | `line.credit or 0` | Số tiền ghi có. | Lấy giá trị từ trường credit của dòng bút toán. Nếu không có giá trị thì lấy 0. | Số dư có (line.credit) | [Code] |
| Business Units / analytic.business_unit_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('code')))` | Mã đơn vị kinh doanh. | Lấy mã từ kế hoạch đơn vị kinh doanh của dòng bút toán, lọc bỏ giá trị rỗng và nối bằng dấu gạch ngang. | Mã đơn vị kinh doanh (analytic.business_unit_plan) | [Code] |
| Name Business Units | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('name')))` | Tên đơn vị kinh doanh. | Lấy tên từ kế hoạch đơn vị kinh doanh của dòng bút toán, lọc bỏ giá trị rỗng và nối bằng dấu gạch đứng. | Tên đơn vị kinh doanh (analytic.business_unit_plan) | [Code] |
| Business Plans / analytic.project_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('code')))` | Hiển thị danh sách mã tài khoản phân tích cho kế hoạch kinh doanh | Hệ thống lấy mã tài khoản phân tích từ kế hoạch kinh doanh và nối các mã này bằng dấu gạch ngang. | Mã tài khoản phân tích của kế hoạch kinh doanh (nhan.code) | [Code] |
| Name Business Plans | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('name')))` | Tên kế hoạch kinh doanh | Hệ thống lấy tên của các tài khoản phân tích từ kế hoạch kinh doanh (analytic.project_plan) và nối lại thành chuỗi bằng dấu gạch đứng. | Tên kế hoạch kinh doanh (Name Business Plans) | [Code] |
| Departments / analytic.department_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('code')))` | [?] | [?] | [?] | [?] |
| Name Departments | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('name')))` | [?] | [?] | [?] | [?] |
| Revenue Items / analytic.revenue_item_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('code')))` | Cho biết mã các hạng mục doanh thu. | Lấy mã từ kế hoạch hạng mục doanh thu và nối bằng dấu gạch ngang. | Mã các hạng mục doanh thu (analytic.revenue_item_plan) | [Code] |
| Name Revenue Items | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('name')))` | Cho biết tên các hạng mục doanh thu. | Lấy tên từ kế hoạch hạng mục doanh thu và nối bằng dấu gạch đứng. | Tên các hạng mục doanh thu (analytic.revenue_item_plan) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo này hiển thị danh sách các hóa đơn khách hàng kèm theo chi tiết các dòng bút toán liên quan. Hệ thống tổng hợp dữ liệu từ các hóa đơn, cho phép theo dõi các thông tin như ngày lập, số tham chiếu, tên khách hàng và các tài khoản kế toán sử dụng.

Báo cáo cung cấp thông tin chi tiết về các đơn vị kinh doanh, kế hoạch kinh doanh, phòng ban và mặt hàng doanh thu thông qua các tài khoản phân tích. Người dùng có thể xem xét sự phân bổ của từng dòng bút toán trên các chiều phân tích này.

#### Bảng cột



#### Ví dụ

Ví dụ số liệu minh họa cho báo cáo:

| Line ID / id | Invoice ID | Accounting Date | Reference | Legal Number | Number | Customer Ref. / partner_ref | Customer / partner_name | Label / name | Account / account_code | Account Name | Debit / debit | Credit / credit | Business Units / analytic.business_unit_plan | Name Business Units | Business Plans / analytic.project_plan | Name Business Plans | Departments / analytic.department_plan | Name Departments | Revenue Items / analytic.revenue_item_plan | Name Revenue Items |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | INV/001 | 01/01/2024 | REF-001 | REG-123 | 1001 | REF-CUST | Khách hàng A | Dòng 1 | 111101 | Tiền mặt | 1000000 | 0 | UNIT-01 | Đơn vị 1 | PLAN-01 | Kế hoạch 1 | DEPT-01 | Phòng 1 | ITEM-01 | Mặt hàng 1 |
| 2 | INV/001 | 01/01/2024 | REF-001 | REG-123 | 1001 | REF-CUST | Khách hàng A | Dòng 2 | 111201 | Giao dịch | 0 | 1000000 | UNIT-01 | Đơn vị 1 | PLAN-01 | Kế hoạch 1 | DEPT-01 | Phòng 1 | ITEM-01 | Mặt hàng 1 |

Kiểm tra phép tính:
1000000 + 0 = 1000000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Accounting Date lấy từ đâu?
Lấy ngày từ trường Ngày hóa đơn của hóa đơn. Nguồn: Ngày hóa đơn. Xem mục 7.

#### Cột Reference lấy từ đâu?
Lấy từ trường Tên hóa đơn. Nguồn: Số tham chiếu (Reference). Xem mục 7.

#### Cột Customer / partner_name lấy từ đâu?
Lấy từ trường Tên khách hàng trên hóa đơn. Nguồn: Tên khách hàng. Xem mục 7.

#### Cột Label / name lấy từ đâu?
Lấy giá trị từ trường name của dòng bút toán. Nguồn: Tên của dòng bút toán. Xem mục 7.

#### Cột Account / account_code lấy từ đâu?
Lấy giá trị từ trường code của tài khoản gắn với dòng bút toán. Nguồn: Mã tài khoản. Xem mục 7.

#### Vì sao báo cáo không hiển thị dòng tổng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
