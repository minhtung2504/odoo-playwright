---
title: Xuất/Nhập hạng mục bút toán
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_account_report:action_print_export_journal_items
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Xuất/Nhập hạng mục bút toán

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo dùng để trích xuất danh sách các hạng mục bút toán từ các chứng từ kế toán. Nhân viên kế toán sử dụng báo cáo này để kiểm tra và đối soát dữ liệu phát sinh trên các tài khoản. Dữ liệu được lấy từ các dòng của bút toán trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì gộp vào một file, mỗi chứng từ một dòng/khối. Bố cục lấy từ file mẫu export_journal_items_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Báo cáo được in từ dữ liệu của dòng bút toán.
*   Mỗi chứng từ được chọn sẽ sinh ra các dòng dữ liệu tương ứng với các trường thông tin trong mẫu in.
*   Mẫu in không chứa điều kiện ẩn/hiện hoặc lọc dòng con nào.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Xuất/Nhập hạng mục bút toán được thiết kế với cấu trúc gồm 24 cột dữ liệu.

Phần đầu
Bao gồm các hàng tiêu đề cột và các ô gộp tiêu đề nhóm.

Phần thân
Phần này chứa dữ liệu chi tiết của các hạng mục bút toán. Hệ thống lặp qua danh sách các dòng dữ liệu để hiển thị các thông tin sau:
- Line ID
- ID
- Accounting Date
- Number
- Reference
- Invoice/Bill Date
- Account
- Account Name
- Partner Ref.
- Partner
- Label
- Serial Number
- Debit
- Credit
- Business Units
- Name Business Units
- Business Plans
- Name Business Plans
- Departments
- Name Departments
- Revenue Items
- Name Revenue Items
- Cost Items
- Name Cost Items

Thứ tự hiển thị các dòng dữ liệu tuân theo thứ tự chứng từ được chọn.

Phần cuối
Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Line ID / id | - | `line.id` | Định danh dòng bút toán | Lấy giá trị ID của dòng bút toán | ID dòng bút toán (Line ID) | [Code] |
| ID | - | `line.move_id.id` | [?] | [?] | [?] | [?] |
| Accounting Date | - | `line.move_id.invoice_date.strftime('%d/%m/%Y') if line.move_id.invoice_date else ''` | Ngày lập hóa đơn | Lấy từ trường Ngày lập hóa đơn trên hóa đơn liên quan. | Ngày lập hóa đơn (invoice_date) | [Code] |
| Number | - | `line.move_id.name or ''` | Số thứ tự của dòng bút toán | Lấy từ trường Tên của bản ghi mẫu bút toán. | Tên của bản ghi mẫu bút toán (nhan) | [Code] |
| Reference | - | `line.move_id.ref or ''` | Số tham chiếu của chứng từ gốc | Lấy từ trường Tham chiếu trên chứng từ gốc | Số tham chiếu (Reference) | [Code] |
| Invoice/Bill Date / invoice_date | - | `line.invoice_date.strftime('%d/%m/%Y') if line.invoice_date else ''` | Ngày lập hóa đơn | Lấy ngày lập hóa đơn từ dòng hóa đơn. Nếu không có ngày lập hóa đơn thì để trống. | Ngày lập hóa đơn (invoice_date) | [Code] |
| Account / account_code | - | `line.account_id.code or ''` | [?] | [?] | [?] | [?] |
| Account Name | - | `line.account_id.name or ''` | Tên tài khoản kế toán | Lấy từ trường Tên tài khoản trên dòng bút toán. | Tên tài khoản (Account Name) | [Code] |
| Partner Ref. / partner_ref | - | `line.partner_id.ref or ''` | [?] | [?] | [?] | [?] |
| Partner / partner_name | - | `line.partner_id.name or ''` | Tên đối tác liên quan đến hạng mục bút toán | Lấy từ trường Tên đối tác (partner_name) của đối tác được chọn. | Tên đối tác (partner_name) | [Code] |
| Label / name | - | `line.name or ''` | [?] | [?] | [?] | [?] |
| Serial Number / serial_no | - | `line.serial_no or ''` | Số hiệu hàng loạt | Lấy giá trị từ trường Số hiệu hàng loạt trên dòng bút toán. | Số hiệu hàng loạt (serial_no) | [Code] |
| Debit / debit | - | `line.debit or 0` | Số tiền ghi nợ | Lấy giá trị từ trường Ghi nợ của dòng bút toán. | Số tiền ghi nợ (line.debit) | [Code] |
| Credit / credit | - | `line.credit or 0` | Số tiền ghi có | Lấy giá trị từ trường Credit (nếu có) hoặc mặc định là 0. | Số tiền ghi có (Credit) | [Code] |
| Business Units / analytic.business_unit_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('code')))` | [?] | [?] | [?] | [?] |
| Name Business Units | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('name')))` | [?] | [?] | [?] | [?] |
| Business Plans / analytic.project_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('code')))` | Cho biết mã kế hoạch kinh doanh. | Lấy mã từ kế hoạch kinh doanh và nối bằng dấu gạch ngang. | Mã kế hoạch kinh doanh (analytic.project_plan) | [Code] |
| Name Business Plans | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('name')))` | Cho biết tên kế hoạch kinh doanh. | Lấy tên từ kế hoạch kinh doanh và nối bằng dấu gạch đứng. | Tên kế hoạch kinh doanh (analytic.project_plan) | [Code] |
| Departments / analytic.department_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('code')))` | Cho biết mã phòng ban. | Lấy mã từ kế hoạch phòng ban và nối bằng dấu gạch ngang. | Mã phòng ban (analytic.department_plan) | [Code] |
| Name Departments | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('name')))` | Cho biết tên phòng ban. | Lấy tên từ kế hoạch phòng ban và nối bằng dấu gạch đứng. | Tên phòng ban (analytic.department_plan) | [Code] |
| Revenue Items / analytic.revenue_item_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('code')))` | Hiển thị danh sách mã tài khoản phân tích cho hạng mục doanh thu | Hệ thống lấy mã tài khoản từ danh sách các tài khoản phân tích được gán cho hạng mục doanh thu trên dòng bút toán. | Mã tài khoản phân tích của hạng mục doanh thu (nhan) | [Code] |
| Name Revenue Items | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('name')))` | Tên các hạng mục doanh thu | Hệ thống lấy danh sách tên từ các tài khoản phân tích thuộc kế hoạch hạng mục doanh thu. | Tên các hạng mục doanh thu (Name Revenue Items) | [Code] |
| Cost Items / analytic.cost_item_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.cost_item_plan']).mapped('code')))` | Danh sách mã tài khoản kế toán của các hạng mục chi phí | Hệ thống lấy mã tài khoản từ các hạng mục chi phí thuộc kế hoạch chi phí. Kết quả hiển thị dạng chuỗi nối tiếp nhau bằng dấu gạch ngang. | Danh sách mã tài khoản kế toán của các hạng mục chi phí (nhan.code) | [Code] |
| Name Cost Items | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.cost_item_plan']).mapped('name')))` | Tên các hạng mục chi phí | Hệ thống lấy danh sách tên các hạng mục chi phí từ kế hoạch hạng mục chi phí. Kết quả trả về dưới dạng chuỗi nối tiếp nhau bằng dấu gạch đứng. | Tên các hạng mục chi phí (Name Cost Items) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo này cho phép trích xuất danh sách các hạng mục bút toán từ các chứng từ kế toán. Người dùng có thể xem chi tiết các thông tin về tài khoản, đối tác, số tiền ghi nợ, ghi có và các thông tin phân tích liên quan đến kế hoạch kinh doanh, phòng ban và hạng mục doanh thu.

#### Bảng cột



#### Ví dụ

Ví dụ số liệu minh họa cho báo cáo:

| Line ID / id | Accounting Date | Number | Reference | Invoice/Bill Date / invoice_date | Account Name | Serial Number / serial_no | Debit / debit | Credit / credit | Business Plans / analytic.project_plan |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 01/01/2024 | INV/001 | REF-001 | 01/01/2024 | 1110000 | SN-001 | 1000000 | 0 | PLAN-01 |
| 2 | 01/01/2024 | INV/001 | REF-001 | 01/01/2024 | 1110000 | SN-001 | 0 | 1000000 | PLAN-01 |

Kiểm tra phép tính:
1000000 (Debit) + 0 (Credit) = 1000000 (Tổng cộng)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Line ID / id lấy từ đâu?
Lấy giá trị ID của dòng bút toán. Nguồn: ID dòng bút toán (Line ID). Xem mục 7.

#### Cột Accounting Date lấy từ đâu?
Lấy từ trường Ngày lập hóa đơn trên hóa đơn liên quan. Nguồn: Ngày lập hóa đơn. Xem mục 7.

#### Cột Number lấy từ đâu?
Lấy từ trường Tên của bản ghi mẫu bút toán. Nguồn: Tên của bản ghi mẫu bút toán (nhan). Xem mục 7.

#### Cột Reference lấy từ đâu?
Lấy từ trường Tham chiếu trên chứng từ gốc. Nguồn: Số tham chiếu (Reference). Xem mục 7.

#### Cột Invoice/Bill Date / invoice_date lấy từ đâu?
Lấy ngày lập hóa đơn từ dòng hóa đơn. Nếu không có ngày lập hóa đơn thì để trống. Nguồn: Ngày lập hóa đơn. Xem mục 7.

#### Vì sao báo cáo thiếu dòng?
Báo cáo in theo chứng từ đang chọn vì không có bộ lọc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
