---
title: Xuất/Nhập hạng mục bút toán
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_account_report:action_print_export_journal_items
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Xuất/Nhập hạng mục bút toán

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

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
*   In từ mẫu Dòng bút toán.
*   Vòng lặp sinh dòng từ các bản ghi trong `_object_`.
*   Chưa xác định [?] điều kiện if trong mẫu ẩn/hiện.
*   Chưa xác định [?] dòng con nào được lọc (filtered) theo điều kiện gì.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo gồm 24 cột dữ liệu. Các cột được nhóm theo các tiêu đề gộp sau:

Nhóm thông tin chung
*   Line ID
*   ID
*   Accounting Date
*   Number
*   Reference
*   Invoice/Bill Date

Nhóm tài khoản và đối tác
*   Account
*   Account Name
*   Partner Ref.
*   Partner

Nhóm chi tiết bút toán
*   Label
*   Serial Number
*   Debit
*   Credit

Nhóm kế hoạch phân tích
*   Business Units (Name Business Units)
*   Business Plans (Name Business Plans)
*   Departments (Name Departments)
*   Revenue Items (Name Revenue Items)
*   Cost Items (Name Cost Items)

Các dòng dữ liệu được sắp xếp theo thứ tự chứng từ được chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Line ID / id | - | `line.id` | Mã định danh của dòng bút toán | Lấy từ trường ID của dòng bút toán | Mường mã định danh của dòng bút toán (Line ID) | [Code] |
| ID | - | `line.move_id.id` | Mã định danh của bút toán | Lấy từ trường ID của bản ghi bút toán | ID (line.move_id.id) | [Code] |
| Accounting Date | - | `line.move_id.invoice_date.strftime('%d/%m/%Y') if line.move_id.invoice_date else ''` | [?] | [?] | [?] | [?] |
| Number | - | `line.move_id.name or ''` | [?] | [?] | [?] | [?] |
| Reference | - | `line.move_id.ref or ''` | Tham chiếu của bút toán. | Lấy từ trường move_id.ref. | Tham chiếu của bút toán (move_id.ref) | [Code] |
| Invoice/Bill Date / invoice_date | - | `line.invoice_date.strftime('%d/%m/%Y') if line.invoice_date else ''` | Ngày hóa đơn/biên lai. | Định dạng ngày từ trường invoice_date nếu có. | Ngày hóa đơn/biên lai (invoice_date) | [Code] |
| Account / account_code | - | `line.account_id.code or ''` | Mã tài khoản. | Lấy từ trường account_id.code. | Mã tài khoản (account_id.code) | [Code] |
| Account Name | - | `line.account_id.name or ''` | Tên tài khoản. | Lấy từ trường account_id.name. | Tên tài khoản (account_id.name) | [Code] |
| Partner Ref. / partner_ref | - | `line.partner_id.ref or ''` | [?] | [?] | [?] | [?] |
| Partner / partner_name | - | `line.partner_id.name or ''` | Tên đối tác liên quan đến hạng mục bút toán | Lấy từ trường Tên đối tác (partner_name) của đối tác được chọn trong hạng mục bút toán. | Tên đối tác (partner_name) | [Code] |
| Label / name | - | `line.name or ''` | [?] | [?] | [?] | [?] |
| Serial Number / serial_no | - | `line.serial_no or ''` | Số hiệu định danh cho từng mặt hàng | Lấy giá trị từ trường Số hiệu định danh của dòng bút toán. | Số hiệu định danh (serial_no) | [Code] |
| Debit / debit | - | `line.debit or 0` | Số tiền ghi nợ | Lấy giá trị từ trường Ghi nợ của dòng bút toán. | Số tiền ghi nợ (line.debit) | [Code] |
| Credit / credit | - | `line.credit or 0` | Số tiền ghi có | Lấy giá trị từ trường Credit (Credit) của dòng bút toán. | Số tiền ghi có (Credit) | [Code] |
| Business Units / analytic.business_unit_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('code')))` | [?] | [?] | [?] | [?] |
| Name Business Units | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('name')))` | [?] | [?] | [?] | [?] |
| Business Plans / analytic.project_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('code')))` | Cho biết mã kế hoạch kinh doanh. | Lấy mã từ kế hoạch kinh doanh và nối bằng dấu gạch ngang. | Mã kế hoạch kinh doanh (analytic.project_plan) | [Code] |
| Name Business Plans | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('name')))` | Cho biết tên kế hoạch kinh doanh. | Lấy tên từ kế hoạch kinh doanh và nối bằng dấu gạch đứng. | Tên kế hoạch kinh doanh (analytic.project_plan) | [Code] |
| Departments / analytic.department_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('code')))` | Cho biết mã phòng ban. | Lấy mã từ kế hoạch phòng ban và nối bằng dấu gạch ngang. | Mã phòng ban (analytic.department_plan) | [Code] |
| Name Departments | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('name')))` | Cho biết tên phòng ban. | Lấy tên từ kế hoạch phòng ban và nối bằng dấu gạch đứng. | Tên phòng ban (analytic.department_plan) | [Code] |
| Revenue Items / analytic.revenue_item_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('code')))` | Hiển thị danh sách các mã tài khoản phân tích cho hạng mục doanh thu. | Hệ thống lấy danh sách các mã tài khoản phân tích từ trường mã tài khoản phân tích theo kế hoạch của hạng mục doanh thu. | Danh sách mã tài khoản phân tích (analytic.revenue_item_plan) | [Code] |
| Name Revenue Items | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.revenue_item_plan']).mapped('name')))` | Tên các hạng mục doanh thu | Hệ thống lấy danh sách tên từ các tài khoản phân tích thuộc kế hoạch hạng mục doanh thu. | Tên hạng mục doanh thu (Name Revenue Items) | [Code] |
| Cost Items / analytic.cost_item_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.cost_item_plan']).mapped('code')))` | Danh sách các mã tài khoản kế toán thuộc kế hoạch hạng mục chi phí | Hệ thống lấy danh sách mã tài khoản từ kế hoạch hạng mục chi phí của dòng bút toán. Các mã tài khoản này được lọc bỏ giá trị rỗng và nối lại bằng dấu gạch ngang. | Danh sách mã tài khoản từ trường kế hoạch hạng mục chi phí (analytic.cost_item_plan) | [Code] |
| Name Cost Items | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.cost_item_plan']).mapped('name')))` | Tên các hạng mục chi phí thuộc kế hoạch hạng mục bút toán | Hệ thống lấy danh sách tên các hạng mục chi phí từ kế hoạch hạng mục bút toán và nối chúng lại thành chuỗi | Tên hạng mục bút toán (Name Cost Items) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo này cho phép xem và trích xuất danh sách các hạng mục bút toán từ các bút toán kế toán. Người dùng có thể theo dõi chi tiết các tài khoản liên quan, số tiền ghi nợ, ghi có và các thông tin phân tích như kế hoạch kinh doanh, phòng ban và hạng mục doanh thu.

#### Bảng cột



#### Ví dụ

Ví dụ số liệu minh họa cho báo cáo Xuất/Nhập hạng mục bút toán.

| Line ID / id | ID | Reference | Account / account_code | Debit / debit | Credit / credit |
|---|---|---|---|---|---|
| 1 | 101 | REF-001 | 1111 | 1000000 | 0 |
| 2 | 101 | REF-001 | 1112 | 0 | 1000000 |
| 3 | 102 | REF-002 | 1111 | 500000 | 0 |

Phép tính kiểm tra:
1000000 (Debit) + 0 (Credit) = 1000000 (Tổng cộng)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Line ID / id lấy từ đâu?
Lấy từ trường ID của dòng bút toán. Nguồn: Mường mã định danh của dòng bút toán (Line ID). Xem mục 7.

#### Cột ID lấy từ đâu?
Lấy từ trường ID của bản ghi bút toán. Nguồn: ID. Xem mục 7.

#### Cột Reference lấy từ đâu?
Lấy từ trường move_id.ref. Nguồn: Tham chiếu của bút toán. Xem mục 7.

#### Cột Invoice/Bill Date / invoice_date lấy từ đâu?
Định dạng ngày từ trường invoice_date nếu có. Nguồn: Ngày hóa đơn/biên lai. Xem mục 7.

#### Cột Account / account_code lấy từ đâu?
Lấy từ trường account_id.code. Nguồn: Mã tài khoản. Xem mục 7.

#### Vì sao báo cáo thiếu dòng?
Báo cáo hiển thị theo chứng từ đang chọn vì không có bộ lọc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
