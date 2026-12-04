---
title: Dòng bút toán đối ứng
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account:move.line.views
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Dòng bút toán đối ứng

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Kế toán → Sổ nhật ký → xb_account.menu_action_move_line_views_form.
- Ai mở được: Tính năng kỹ thuật.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Dòng bút toán đối ứng giúp kế toán phân tích các cặp bút toán đối ứng trong sổ nhật ký. Báo cáo này được sử dụng để kiểm tra tính cân đối của các dòng bút toán dựa trên các quan hệ đối ứng được thiết lập. Dữ liệu được lấy từ các dòng bút toán của các chứng từ kế toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Kế toán → Sổ nhật ký → xb_account.menu_action_move_line_views_form | Tính năng kỹ thuật |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng danh sách (tree) và hỗ trợ xuất file PDF, Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các dòng bút toán của sổ nhật ký.
*   Hệ thống lấy dữ liệu từ các bút toán có sự liên kết giữa các dòng (line_group, move_id).
*   Điều kiện chọn dòng bao gồm các bút toán có số dư bên Nợ khác 0 thì lấy các bút toán đối ứng có số dư bên Có khác 0 và ngược lại.
*   Dữ liệu được lọc theo công ty, loại sổ nhật ký và trạng thái của bút toán.
*   Dữ liệu hiển thị bao gồm ngày chứng từ, ngày đến hạn, loại tiền tệ, mã tài khoản, loại tài khoản, đối tác, sản phẩm và số lượng.
*   Các dòng bút toán thuộc loại nhiều đối tác (is_manyxmany = True) sẽ không hiển thị thông tin tài khoản đối ứng và đối tác đối ứng.
*   Dữ liệu được tính toán dựa trên số dư của dòng bút toán sau khi đã nhân với dấu đảo ngược (storno_sign).
*   Dòng bút toán bị loại hoặc không hiển thị đầy đủ thông tin đối ứng nếu thuộc loại nhiều đối tác.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Dòng bút toán đối ứng hiển thị danh sách các bút toán dựa trên sự đối chiếu giữa các dòng có số dư khác 0. Hệ thống nhóm dữ liệu dựa trên các trường thông tin từ sổ nhật ký và tài khoản đối ứng.

Báo cáo được sắp xếp theo thứ tự mặc định từ dữ liệu truy vấn. Các dòng dữ liệu bao gồm thông tin về ngày chứng từ, loại bút toán, tài khoản, đối tác và các giá trị số dư tính toán dựa trên quy tắc đối ứng.

Dòng tổng nằm ở cuối mỗi nhóm dữ liệu hoặc cuối báo cáo tùy thuộc vào cách nhóm dữ liệu của người dùng.

> **Lưu ý:** Hệ thống xác định dòng đối ứng dựa trên điều kiện: nếu một dòng có số dư bên Nợ khác 0 thì hệ thống tìm dòng có số dư bên Có khác 0 và ngược lại.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tài khoản | Account | `account_id` | Cho biết tài khoản kế toán của dòng bút toán. | Lấy từ trường account_id của dòng bút toán. | Tài khoản (account_id) | [Code] |
| Bút toán | Journal Entry | `move_id` | Cho biết bút toán gốc. | Lấy từ trường move_id của dòng bút toán. | Bút toán (move_id) | [Code] |
| Đối tượng | Partner | `partner_id` | Cho biết đối tượng liên quan. | Lấy từ trường partner_id của dòng bút toán. | Đối tượng (partner_id) | [Code] |
| Sản phẩm | Product | `product_id` | Cho biết sản phẩm liên quan. | Lấy từ trường product_id của dòng bút toán. | Sản phẩm (product_id) | [Code] |
| Nhật ký | Journal | `journal_id` | Cho biết nhật ký kế toán. | Lấy từ trường journal_id của dòng bút toán. | Nhật ký (journal_id) | [Code] |
| Phân bổ phân tích | Analytic Distribution | `analytic_distribution` | Phần trăm phân bổ cho các trung tâm chi phí hoặc dự án. | Lấy từ trường phân bổ phân tích (analytic_distribution). | Phần trăm phân bổ phân tích (analytic_distribution) | [Code] |
| Ngày | Date | `date` | Ngày của bút toán. | Lấy từ trường ngày (date). | Ngày của bút toán (date) | [Code] |
| Ngày đến hạn | Due Date | `date_maturity` | Ngày đến hạn của bút toán. | Lấy giá trị nhỏ nhất của trường ngày đến hạn (date_maturity). | Ngày đến hạn của bút toán (date_maturity) | [Code] |
| Công ty | Company | `company_id` | Công ty chủ quản của bút toán. | Lấy từ trường công ty (company_id). | Công ty của bút toán (company_id) | [Code] |
| Tiền tệ công ty | Company Currency | `company_currency_id` | Đơn vị tiền tệ của công ty. | Lấy từ trường tiền tệ công ty (company_currency_id). | Tiền tệ công ty của bút toán (company_currency_id) | [Code] |
| Nợ | Debit | `debit` | Số tiền nợ của bút toán. | Tính dựa trên tổng số dư của dòng bút toán nhân với dấu đảo ngược (storno_sign). Nếu dòng bút toán thuộc cấu hình nhiều đối ứng, hệ thống so sánh và lấy giá trị từ tài khoản đối ứng. | Số nợ (aml.balance) | [Code] |
| Có | Credit | `credit` | Số tiền có của bút toán. | Tính dựa trên tổng số dư của dòng bút toán nhân với dấu đảo ngược (storno_sign). Nếu dòng bút toán thuộc cấu hình nhiều đối ứng, hệ thống so sánh và lấy giá trị từ tài khoản đối ứng. | Số có (aml.balance) | [Code] |
| Số dư | Balance | `balance` | Số dư của dòng bút toán. | Tính bằng cách lấy số nợ trừ đi số có của dòng bút toán. | Số dư (aml.balance) | [Code] |
| Số tiền còn lại | Amount Residual | `amount_residual` | Số tiền còn lại của bút toán. | Chưa xác định [?] | Số tiền còn lại (amount_residual) | [?] |
| Ngoại tệ | Amount Currency | `amount_currency` | Số tiền ngoại tệ của bút toán. | Chưa xác định [?] | Ngoại tệ (amount_currency) | [?] |
| Tiền tệ | Currency | `currency_id` | Đơn vị tiền tệ của bút toán. | Lấy từ trường currency_id trên bút toán. | Đơn vị tiền tệ (currency_id) | [Code] |
| Thanh toán | Payment | `payment_id` | Thông tin thanh toán liên quan. | Lấy từ trường payment_id trên bút toán. | Thanh toán (payment_id) | [Code] |
| Nhãn | Label | `name` | Nhãn của bút toán. | Lấy từ trường name trên bút toán. | Nhãn (name) | [Code] |
| Đối ứng thanh toán | Description Counterpart | `description_ctp` | Mô tả đối ứng thanh toán. | Lấy từ trường description_ctp khi am.is_manyxmany là False. | Đối ứng thanh toán (description_ctp) | [Code] |
| Tham chiếu | Reference | `ref` | [?] | Lấy từ trường ref trên bút toán. | Tham chiếu (ref) | [Code] |
| Số bút toán | Move Name | `move_name` | Số của bút toán | Lấy giá trị từ trường move_name. | Số của bút toán (move_name) | [Code] |
| Loại tài khoản | Account Type | `account_type` | Loại tài khoản | Lấy giá trị từ trường account_type. | Loại tài khoản (account_type) | [Code] |
| Hạng mục bút toán | Journal Items | `aml_ids` | Hạng mục bút toán | Lấy giá trị từ trường aml_ids. | Hạng mục bút toán (aml_ids) | [Code] |
| TK đối ứng | Counterpart Account | `ctp_account_id` | ID của tài khoản đối ứng | Lấy giá trị từ trường ctp_account_id khi am.is_manyxmany là False. | ID của tài khoản đối ứng (ctp_account_id) | [Code] |
| TK đối ứng | Counterpart Account Name | `ctp_account_name` | Tên của tài khoản đối ứng | Lấy giá trị từ trường ctp_account_name khi am.is_manyxmany là False. | Tên của tài khoản đối ứng (ctp_account_name) | [Code] |
| Đối tượng đối ứng | Counterpart Partner | `ctp_partner_id` | Đối tượng đối ứng | Lấy từ trường partner_id của đối tượng đối ứng khi am.is_manyxmany là False. | Đối tượng đối ứng (ctp_partner_id) | [Code] |
| Mã TK đối ứng | Counterpart Account Code | `ctp_account_code` | Mã TK đối ứng | Lấy từ trường code của đối tượng đối ứng khi am.is_manyxmany là False. | Mã TK đối ứng (ctp_account_code) | [Code] |
| Mã tài khoản | Account Code | `account_code` | Mã tài khoản | Lấy từ trường code của tài khoản. | Mã tài khoản (account_code) | [Code] |
| Ngày chứng từ | Document Date | `document_date` | Ngày chứng từ | Lấy giá trị lớn nhất của document_date nếu không rỗng, nếu không thì lấy giá trị lớn nhất của date. | Ngày chứng từ (document_date) | [Code] |
| Số đối soát | Matching Number | `full_reconcile_id` | Số đối soát | Lấy từ trường full_reconcile_id của dòng bút toán. | Số đối soát (full_reconcile_id) | [Code] |
| Là bên nợ | Is Debit | `is_debit` | Cho biết dòng bút toán là bên nợ. | Tính dựa trên tổng số dư (balance) nhân với dấu đảo ngược (storno_sign). Nếu kết quả lớn hơn 0 thì trả về true. | Trạng thái bên nợ của dòng bút toán (is_debit) | [Code] |
| Số lượng còn lại | Balance Qty | `product_qty_balance` | Cho biết số lượng còn lại. | Tính bằng tổng (SUM) của trường product_qty_balance. | Số lượng còn lại của dòng bút toán (product_qty_balance) | [Code] |
| Số lượng bên nợ | Debit Qty | `product_qty_debit` | Cho biết số lượng bên nợ. | Tính bằng tổng (SUM) của trường product_qty_debit. | Số lượng bên nợ của dòng bút toán (product_qty_debit) | [Code] |
| Số lượng bên có | Credit Qty | `product_qty_credit` | Cho biết số lượng bên có. | Tính bằng tổng (SUM) của trường product_qty_credit. | Số lượng bên có của dòng bút toán (product_qty_credit) | [Code] |
| Số lượng | Qty | `quantity` | Cho biết số lượng. | Tính bằng tổng (SUM) của trường quantity. | Số lượng của dòng bút toán (quantity) | [Code] |
| Trạng thái | Status | `parent_state` | Trạng thái của chứng từ gốc. | Lấy từ trường trạng thái của chứng từ. | Trạng thái của chứng từ (am.state) | [Code] |
| Loại | Type | `move_type` | Loại chứng từ. | Lấy từ trường loại chứng từ. | Loại chứng từ (am.move_type) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

Không có số dư đầu kỳ.

Không có số dư cuối kỳ.

## 9. Ví dụ
Số liệu minh họa. Điều kiện: Dòng bút toán đối ứng cho chứng từ kế toán. Tài khoản 1111, 1122, 1311, 1521, 2111, 3311, 3331, 3381.

| Ngày | Số hiệu | Diễn giải | TK đối ứng | PS Nợ | PS Có | Số dư Nợ | Số dư Có |
|---|---|---|---|---|---|---|---|
| - | - | Số dư đầu kỳ | - | - | - | - | - |
| 01/01 | INV-001 | Doanh thu bán hàng | 1311 | 1.000.000.000 | - | 1.000.000.000 | - |
| 01/01 | - | - | 1311 | - | 1.000.000.000 | - | - |
| 01/01 | INV-001 | - | 1122 | - | 1.000.000.000 | - | 1.000.000.000 |
| 01/01 | INV-011 | - | - | 1.000.000.000 | - | - | - |
| - | - | Cộng số phát sinh | - | 2.000.000.000 | 2.000.000.000 | - | - |
| - | - | Số dư cuối kỳ | - | - | - | - | - |

Kiểm tra: - + 2.000.000.000 - 2.000.000.000 = -.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Kế toán → Sổ nhật ký → xb_account.menu_action_move_line_views_form | Tính năng kỹ thuật |

## 12. Hỏi đáp
#### Cột Nợ lấy từ đâu?
Tính dựa trên tổng số dư của dòng bút toán nhân với dấu đảo ngược (storno_sign). Nếu dòng bút toán thuộc cấu hình nhiều đối ứng, hệ thống so sánh và lấy giá trị từ tài khoản đối ứng. Nguồn: Số nợ. Xem mục 7.

#### Cột Có lấy từ đâu?
Tính dựa trên tổng số dư của dòng bút toán nhân với dấu đảo ngược (storno_sign). Nếu dòng bút toán thuộc cấu hình nhiều đối ứng, hệ thống so sánh và lấy giá trị từ tài khoản đối ứng. Nguồn: Số có. Xem mục 7.

#### Cột Số dư lấy từ đâu?
Tính bằng cách lấy số nợ trừ đi số có của dòng bút toán. Nguồn: Số dư. Xem mục 7.

#### Cột Số lượng còn lại lấy từ đâu?
Tính bằng tổng (SUM) của trường product_qty_balance. Nguồn: Số lượng còn lại của dòng bút toán. Xem mục 7.

#### Cột Số lượng bên nợ lấy từ đâu?
Tính bằng tổng (SUM) của trường product_qty_debit. Nguồn: Số lượng bên nợ của dòng bút toán. Xem mục 7.

#### Vì sao báo cáo không có số dư đầu kỳ và cuối kỳ?
Hệ thống không thiết lập dòng số dư đầu kỳ và cuối kỳ cho báo cáo này.

#### Vì sao báo cáo không có dòng tổng?
Hập thể hiện tại không có dòng tổng riêng cho báo cáo này.

#### Vì sao báo cáo thiếu dòng dữ liệu?
Điều kiện lọc dữ liệu hiển thị trên báo cáo được xác định bởi các trường tại mục 7 [?].

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
