---
title: Xuất/Nhập hóa đơn nhà cung cấp
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: cc1_account_report:action_print_export_vendor_bill
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Xuất/Nhập hóa đơn nhà cung cấp

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Xuất/Nhập hóa đơn nhà cung cấp được sử dụng để trích xuất dữ liệu chi tiết về các hóa đơn từ nhà cung cấp vào hệ thống. Nhân viên kế toán sử dụng báo cáo này để đối soát dữ liệu và lưu trữ hồ sơ. Dữ liệu được lấy từ các chứng từ hóa đơn trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì gộp vào một file, mỗi chứng từ một dòng/khối. Bố cục lấy từ file mẫu export_vendor_bill_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được trích xuất từ chứng từ hóa đơn nhà cung cấp.
*   Hệ thống thực hiện vòng lặp để sinh ra các dòng dữ liệu từ danh sách dòng của từng chứng từ được chọn.
*   Dòng dữ liệu được lọc để loại bỏ các loại dòng là phần mục hoặc ghi chú.
*   Dòng dữ liệu được sắp xếp theo nhóm dòng, sau đó đến số tiền Nợ giảm dần và số tiền Có tăng dần.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm các hàng tiêu đề cột và các ô gộp.

Phần thân của báo cáo được sinh ra từ vòng lặp các dòng của hóa đơn. Báo cáo hiển thị 22 cột dữ liệu bao gồm:
- Nhóm thông tin định danh: ID dòng, ID hóa đơn, Ngày ghi sổ, Ngày hóa đơn, Tham chiếu, Số pháp lý, Số hiệu.
- Nhóm thông tin đối tác: Tham chiếu đối tác, Tên đối tác.
- Nhóm thông tin tài khoản: Mã tài khoản, Tên tài khoản, Nhãn dòng, Số tiền Nợ, Số tiền Có.
- Nhóm thông tin phân tích: Đơn vị kinh doanh, Kế hoạch kinh doanh, Phòng ban, Khoản mục chi phí.

Thứ tự dòng hiển thị dựa trên thứ tự chứng từ được chọn, sắp xếp theo nhóm dòng, sau đó là Số tiền Nợ giảm dần và Số tiền Có giảm dần.

> **Lưu ý:** Báo cáo không có dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Line ID / id | - | `line.id` | [?] | [?] | [?] | [?] |
| Bill ID | - | `invoice.id` | [?] | [?] | [?] | [?] |
| Accounting Date | - | `invoice.date.strftime('%d/%m/%Y') if invoice.date else ''` | [?] | [?] | [?] | [?] |
| Bill Date | - | `invoice.invoice_date.strftime('%d/%m/%Y') if invoice.invoice_date else ''` | Ngày lập hóa đơn | Lấy ngày từ trường Ngày hóa đơn của hóa đơn. | Ngày hóa đơn (invoice_date) | [Code] |
| Reference | - | `invoice.name or ''` | Số tham chiếu của hóa đơn | Lấy từ trường Tên hóa đơn. | Số tham chiếu (invoice.name) | [Code] |
| Legal Number | - | `invoice.serial_no or ''` | [?] | [?] | [?] | [?] |
| Number | - | `invoice.ref or ''` | [?] | [?] | [?] | [?] |
| Vendor Ref. / partner_ref | - | `line.partner_id.ref or ''` | Mã tham chiếu của nhà cung cấp | Lấy từ trường Mã tham chiếu trên đối tác | Mã tham chiếu của nhà cung cấp (Vendor Ref. / partner_ref) | [Code] |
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
| Reference | - | `invoice.name or ''` | Số tham chiếu của hóa đơn | Lấy giá trị từ trường Tên hóa đơn | Số tham chiếu (Reference) | [Code] |
| Legal Number | - | `invoice.serial_no or ''` | [?] | [?] | [?] | [?] |
| Number | - | `invoice.ref or ''` | [?] | [?] | [?] | [?] |
| Vendor Ref. / partner_ref | - | `line.partner_id.ref or ''` | Số tham chiếu của nhà cung cấp | Lấy từ trường tham chiếu của đối tác. | Số tham chiếu của nhà cung cấp (Vendor Ref. / partner_ref) | [Code] |
| Vendor / partner_name | - | `invoice.partner_id.name or ''` | [?] | [?] | [?] | [?] |
| Account / account_code | - | `line.account_id.code or ''` | Mã tài khoản kế toán cho từng dòng hóa đơn | Lấy từ trường Mã tài khoản trên loại tài khoản của dòng hóa đơn | Mã tài khoản (account_code) | [Code] |
| Account Name | - | `line.account_id.name or ''` | Tên tài khoản kế toán được sử dụng cho từng dòng hóa đơn | Lấy giá trị từ trường Tên tài khoản trên đối tượng Tài khoản kế toán. | Tên tài khoản (Account Name) | [Code] |
| Label / name | - | `line.name or ''` | Tên sản phẩm hoặc dịch vụ | Lấy từ trường Tên sản phẩm hoặc dịch vụ trên dòng hóa đơn. | Tên sản phẩm hoặc dịch vụ (line.name) | [Code] |
| Debit / debit | - | `line.debit or 0` | [?] | [?] | [?] | [?] |
| Credit / credit | - | `line.credit or 0` | [?] | [?] | [?] | [?] |
| Business Units / analytic.business_unit_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('code')))` | Hiển thị mã đơn vị kinh doanh thuộc kế hoạch đơn vị kinh doanh. | [?] | Mã đơn vị kinh doanh (analytic.business_unit_plan) | [Code] |
| Name Business Units | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.business_unit_plan']).mapped('name')))` | [?] | [?] | [?] | [?] |
| Business Plans / analytic.project_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('code')))` | [?] | [?] | [?] | [?] |
| Name Business Plans | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.project_plan']).mapped('name')))` | Tên kế hoạch kinh doanh | Hệ thống lấy danh sách tên kế hoạch kinh doanh từ các tài khoản phân tích có trong dòng hóa đơn. Kết quả được nối thành chuỗi bằng dấu gầy. | Tên kế hoạch kinh doanh (name) | [Code] |
| Departments / analytic.department_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('code')))` | [?] | [?] | [?] | [?] |
| Name Departments | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.department_plan']).mapped('name')))` | [?] | [?] | [?] | [?] |
| Cost Item / analytic.cost_item_plan | - | `' - '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.cost_item_plan']).mapped('code')))` | [?] | [?] | [?] | [?] |
| Name Cost Item | - | `' | '.join(filter(None, line._get_analytic_accounts_by_keys_plan(['analytic.cost_item_plan']).mapped('name')))` | Tên các mục chi phí | Hệ thống lấy tên từ các tài khoản phân tích thuộc kế hoạch chi phí (analytic.cost_item_plan). | Tên mục chi phí (Name Cost Item) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Bill Date | Reference | Account Name | Label / name | Business Plans / analytic.project_plan | Departments / analytic.department_plan |
|---|---|---|---|---|---|
| 01/01/2024 | INV/2024/001 | 1111 | Dịch vụ tư vấn | PRJ-01 | DEP-01 |
| 02/01/2024 | INV/2024/002 | 1112 | Thiết bị văn phòng | PRJ-02 | DEP-02 |
| 03/01/2024 | INV/2024/003 | 1113 | Phần mềm | PRJ-01 | DEP-01 |

Kiểm tra phép tính:
Số dòng trong bảng (3) = Tổng số dòng hiển thị (3)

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
Lấy từ trường Tên hóa đơn. Nguồn: Số tham chiếu. Xem mục 7.

#### Cột Vendor Ref. / partner_ref lấy từ đâu?
Lấy từ trường Mã tham chiếu trên đối tác. Nguồn: Mã tham chiếu của nhà cung cấp. Xem mục 7.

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
