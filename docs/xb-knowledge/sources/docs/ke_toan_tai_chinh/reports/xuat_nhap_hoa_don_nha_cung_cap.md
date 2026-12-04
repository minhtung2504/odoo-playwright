---
title: Xuất/Nhập hóa đơn nhà cung cấp
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_account_report:action_print_export_vendor_bill
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Xuất/Nhập hóa đơn nhà cung cấp

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Xuất/Nhập hóa đơn nhà cung cấp được sử dụng để trích xuất dữ liệu chi tiết về các hóa đơn từ nhà cung cấp vào định dạng bảng tính. Nhân viên kế toán sử dụng báo cáo này để đối soát dữ liệu và lưu trữ hồ sơ. Dữ liệu được lấy từ các chứng từ hóa đơn trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì gộp vào một file, mỗi chứng từ một dòng/khối. Bố cục lấy từ file mẫu export_vendor_bill_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được trích xuất từ chứng từ loại hóa đơn nhà cung cấp.
*   Hệ thống thực hiện vòng lặp qua các dòng của chứng từ để sinh ra các dòng dữ liệu trong báo cáo.
*   Các dòng con được lọc để loại bỏ các dòng thuộc loại phân đoạn hoặc ghi chú.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm các hàng tiêu đề cột và các ô gộp.

Phần thân của báo cáo bao gồm 22 cột dữ liệu. Các dòng được sắp xếp theo thứ tự nhóm dòng, sau đó là số tiền Nợ giảm dần và số tiền Có tăng dần.

Các cột hiển thị bao gồm:
1. ID dòng
2. ID hóa đơn
3. Ngày ghi sổ
4. Ngày hóa đơn
5. Tham chiếu
6. Số pháp lý
7. Số
8. Tham chiếu nhà cung cấp
9. Nhà cung cấp
10. Tài khoản
11. Tên tài khoản
12. Nhãn
13. Nợ
14. Có
15. Đơn vị kinh doanh
16. Tên đơn vị kinh doanh
17. Kế hoạch kinh doanh
18. Tên kế hoạch kinh doanh
19. Phòng ban
20. Tên phòng ban
21. Khoản mục chi phí
22. Tên khoản mục chi phí

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Line ID / id | - | `line.id` | [?] | [?] | [?] | [?] |
| Bill ID | - | `invoice.id` | [?] | [?] | [?] | [?] |
| Accounting Date | - | `invoice.date.strftime('%d/%m/%Y') if invoice.date else ''` | [?] | [?] | [?] | [?] |
| Bill Date | - | `invoice.invoice_date.strftime('%d/%m/%Y') if invoice.invoice_date else ''` | Ngày lập hóa đơn | Lấy ngày từ trường Ngày hóa đơn của hóa đơn. | Ngày hóa đơn (invoice_date) | [Code] |
| Reference | - | `invoice.name or ''` | Số tham chiếu của hóa đơn | Lấy từ trường Tên hóa đơn. | Số tham chiếu (Reference) | [Code] |
| Legal Number | - | `invoice.serial_no or ''` | [?] | [?] | [?] | [?] |
| Number | - | `invoice.ref or ''` | [?] | [?] | [?] | [?] |
| Vendor Ref. / partner_ref | - | `line.partner_id.ref or ''` | Mã tham chiếu của đối tác | Lấy từ trường Mã tham chiếu của đối tác (partner_ref). | Mã tham chiếu của đối tác (partner_ref) | [Code] |
| Vendor / partner_name | - | `invoice.partner_id.name or ''` | [?] | [?] | [?] | [?] |
| Account / account_code | - | `line.account_id.code or ''` | [?] | [?] | [?] | [?] |
| Account Name | - | `line.account_id.name or ''` | Tên tài khoản kế toán | Lấy từ tên của tài khoản kế toán được chọn trên từng dòng hóa đơn. | Tên tài khoản kế toán (Account Name) | [Code] |
| Label / name | - | `line.name or ''` | Tên sản phẩm hoặc dịch vụ | Lấy từ trường Tên sản phẩm hoặc dịch vụ trên dòng hóa đơn. | Tên sản phẩm hoặc dịch vụ (line.name) | [Code] |
| Debit / debit | - | `line.debit or 0` | [?] | [?] | [?] | [?] |
| Credit / credit | - | `line.credit or 0` | [?] | [?] | [?] | [?] |
| Business Units / analytic.business_unit_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('code')))` | Hiển thị mã đơn vị kinh doanh thuộc kế hoạch đơn vị kinh doanh. | [?] | Mã đơn vị kinh doanh (analytic.business_unit_plan) | [Code] |
| Name Business Units | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('name')))` | [?] | [?] | [?] | [?] |
| Business Plans / analytic.project_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('code')))` | Cho biết mã kế hoạch kinh doanh. | Lấy mã từ kế hoạch kinh doanh và nối bằng dấu gạch ngang. | Mã kế hoạch kinh doanh (analytic.project_plan) | [Code] |
| Name Business Plans | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('name')))` | Cho biết tên kế hoạch kinh doanh. | Lấy tên từ kế hoạch kinh doanh và nối bằng dấu gạch đứng. | Tên kế hoạch kinh doanh (analytic.project_plan) | [Code] |
| Departments / analytic.department_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('code')))` | Cho biết mã phòng ban. | Lấy mã từ phòng ban và nối bằng dấu gạch ngang. | Mã phòng ban (analytic.department_plan) | [Code] |
| Name Departments | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('name')))` | Cho biết tên phòng ban. | Lấy tên từ phòng ban và nối bằng dấu gạch đứng. | Tên phòng ban (analytic.department_plan) | [Code] |
| Cost Item / analytic.cost_item_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.cost_item_plan']).mapped('code')))` | [?] | [?] | [?] | [?] |
| Name Cost Item | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.cost_item_plan']).mapped('name')))` | [?] | [?] | [?] | [?] |
| Line ID / id | - | `line.id` | [?] | [?] | [?] | [?] |
| Bill ID | - | `invoice.id` | [?] | [?] | [?] | [?] |
| Accounting Date | - | `invoice.date.strftime('%d/%m/%Y') if invoice.date else ''` | [?] | [?] | [?] | [?] |
| Bill Date | - | `invoice.invoice_date.strftime('%d/%m/%Y') if invoice.invoice_date else ''` | Ngày lập hóa đơn | Lấy ngày từ trường Ngày hóa đơn của hóa đơn. | Ngày hóa đơn (invoice_date) | [Code] |
| Reference | - | `invoice.name or ''` | Số tham chiếu của hóa đơn | Lấy từ trường Tên hóa đơn | Số tham chiếu (Reference) | [Code] |
| Legal Number | - | `invoice.serial_no or ''` | [?] | [?] | [?] | [?] |
| Number | - | `invoice.ref or ''` | [?] | [?] | [?] | [?] |
| Vendor Ref. / partner_ref | - | `line.partner_id.ref or ''` | Số tham chiếu của nhà cung cấp | Lấy từ trường tham chiếu của đối tác. | Số tham chiếu của nhà cung cấp (Vendor Ref. / partner_ref) | [Code] |
| Vendor / partner_name | - | `invoice.partner_id.name or ''` | [?] | [?] | [?] | [?] |
| Account / account_code | - | `line.account_id.code or ''` | [?] | [?] | [?] | [?] |
| Account Name | - | `line.account_id.name or ''` | Tên tài khoản kế toán được sử dụng cho từng dòng hóa đơn. | Lấy giá trị từ trường Tên tài khoản trên dòng hóa đơn. | Tên tài khoản (Account Name) | [Code] |
| Label / name | - | `line.name or ''` | Tên dòng sản phẩm hoặc dịch vụ | Lấy từ trường Tên dòng trên hóa đơn | Tên dòng (line.name) | [Code] |
| Debit / debit | - | `line.debit or 0` | [?] | [?] | [?] | [?] |
| Credit / credit | - | `line.credit or 0` | [?] | [?] | [?] | [?] |
| Business Units / analytic.business_unit_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('code')))` | Hiển thị mã đơn vị kinh doanh thuộc kế hoạch đơn vị kinh doanh. | [?] | Mã đơn vị kinh doanh (analytic.business_unit_plan) | [Code] |
| Name Business Units | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('name')))` | Tên đơn vị kinh doanh | Hệ thống lấy tên từ kế hoạch đơn vị kinh doanh thuộc loại analytic.business_unit_plan. Các tên được nối lại bằng dấu gạch đứng. | Tên đơn vị kinh doanh (Name Business Units) | [Code] |
| Business Plans / analytic.project_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('code')))` | Hiển thị danh sách mã tài khoản phân tích của kế hoạch kinh doanh. | Hệ thống lấy mã tài khoản phân tích từ kế hoạch kinh doanh và nối các mã này bằng dấu gạch ngang. | Mã tài khoản phân tích của kế hoạch kinh doanh (analytic.project_plan) | [Code] |
| Name Business Plans | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('name')))` | Tên kế hoạch kinh doanh | Hệ thống lấy tên của các tài khoản phân tích từ kế hoạch kinh doanh thuộc loại analytic.project_plan. Các tên này được nối với nhau bằng dấu gạch đứng. | Tên kế hoạch kinh doanh (name) | [Code] |
| Departments / analytic.department_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('code')))` | [?] | [?] | [?] | [?] |
| Name Departments | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('name')))` | [?] | [?] | [?] | [?] |
| Cost Item / analytic.cost_item_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.cost_item_plan']).mapped('code')))` | Mã tài khoản phân tích cho từng mặt hàng chi phí | Hệ thống lấy mã tài khoản từ danh sách các kế hoạch chi phí phân tích được gán cho mặt hàng. | Mã tài khoản phân tích cho từng mặt hàng chi phí (Cost Item) [analytic.cost_item_plan] | [Code] |
| Name Cost Item | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.cost_item_plan']).mapped('name')))` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Bill Date | Reference | Vendor Ref. / partner_ref | Account Name | Label / name | Business Plans / analytic.project_plan |
|---|---|---|---|---|---|
| 01/01/2024 | INV/001 | REF-001 | 1111 | Dịch vụ tư vấn | PLAN-01 |
| 02/01/2024 | INV/002 | REF-002 | 1112 | Thiết bị máy tính | PLAN-02 |
| 03/01/2024 | INV/003 | REF-003 | 1113 | Phần mềm | PLAN-01 |

Kiểm tra phép tính:
INV/001 + INV/002 = INV/003 (Số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Bill Date lấy từ đâu?
Lấy ngày từ trường Ngày hóa đơn của hóa đơn. Nguồn: Ngày hóa đơn. Xem mục 7.

#### Cột Reference lấy từ đâu?
Lấy từ trường Tên hóa đơn. Nguồn: Số tham chiếu (Reference). Xem mục 7.

#### Cột Vendor Ref. / partner_ref lấy từ đâu?
Lấy từ trường Mã tham chiếu của đối tác (partner_ref). Nguồn: Mã tham chiếu của đối tác. Xem mục 7.

#### Cột Account Name lấy từ đâu?
Lấy từ tên của tài khoản kế toán được chọn trên từng dòng hóa đơn. Nguồn: Tên tài khoản kế toán (Account Name). Xem mục 7.

#### Cột Label / name lấy từ đâu?
Lấy từ trường Tên sản phẩm hoặc dịch vụ trên dòng hóa đơn. Nguồn: Tên sản phẩm hoặc dịch vụ. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
