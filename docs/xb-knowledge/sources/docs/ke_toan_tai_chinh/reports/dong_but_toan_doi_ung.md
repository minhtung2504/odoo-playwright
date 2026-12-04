---
title: Dòng bút toán đối ứng
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account:move.line.views
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Dòng bút toán đối ứng

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Kế toán → Sổ nhật ký → xb_account.menu_action_move_line_views_form.
- Ai mở được: Tính năng kỹ thuật.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Dòng bút toán đối ứng được sử dụng để phân tích các bút toán có quan hệ đối ứng giữa các tài khoản kế toán. Báo cáo này phục vụ cho nhân viên kế toán trong việc kiểm tra tính cân đối của các dòng bút toán và xác định các tài khoản đối ứng tương ứng. Dữ liệu được lấy từ các bút toán trong Sổ nhật ký.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Kế toán → Sổ nhật ký → xb_account.menu_action_move_line_views_form | Tính năng kỹ thuật |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng danh sách và hỗ trợ xuất file PDF hoặc Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các dòng bút toán (`account.move.line`) thuộc các bút toán (`account.move`) có liên kết với nhau.
*   Hệ thống chọn các dòng có sự đối ứng giữa bên Nợ và bên Có (nếu một dòng có số dư bên Nợ khác 0 thì dòng đối ứng phải có số dư bên Có khác 0 và ngược lại).
*   Dữ liệu được lấy từ các bút toán thuộc công ty và loại tiền tệ được chọn trong bộ lọc.
*   Các dòng thuộc bút toán có loại bút toán (`move_type`) và trạng thái (`state`) thỏa mãn điều kiện lọc được giữ lại.
*   Dữ liệu bao gồm các thông tin về ngày chứng từ, ngày đến hạn, loại tiền tệ, mã tài khoản, loại tài khoản, đối tác, sản phẩm và số lượng sản phẩm.
*   Các dòng có thuộc tính `is_manyxmany` là `False` sẽ được lấy kèm thông tin tài khoản đối ứng, tên tài khoản đối ứng, đối tác đối ứng và mã tài khoản đối ứng.
*   Dữ liệu được nhóm và tính tổng theo các trường thông tin của dòng bút toán và tài khoản.
*   Các dòng không thỏa mãn điều kiện đối ứng giữa Nợ và Có hoặc không thuộc phạm vi lọc của công ty/loại tiền tệ sẽ bị loại bỏ.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Dòng bút toán đối ứng hiển thị danh sách các dòng bút toán kèm theo thông tin tài khoản đối ứng. Báo cáo được nhóm theo các thông tin định danh của bút toán và tài khoản.

Các dòng dữ liệu được sắp xếp theo thứ tự:
1. Ngày chứng từ
2. Mã tài khoản
3. Tên tài khoản
4. Đối tác
5. Tên bút toán

Dòng tổng được hiển thị ở cuối mỗi nhóm dữ liệu.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tài khoản | Account | `account_id` | Cho biết tài khoản kế toán của dòng bút toán. | Lấy từ trường account_id. | Tài khoản (account_id) | [Code] |
| Bút toán | Journal Entry | `move_id` | Cho biết bút toán gốc. | Lấy từ trường move_id. | Bút toán (move_id) | [Code] |
| Đối tượng | Partner | `partner_id` | Cho biết đối tượng liên quan đến dòng bút toán. | Lấy từ trường partner_id. | Đối tượng (partner_id) | [Code] |
| Sản phẩm | Product | `product_id` | Cho biết sản phẩm liên quan đến dòng bút toán. | Lấy từ trường product_id. | Sản phẩm (product_id) | [Code] |
| Nhật ký | Journal | `journal_id` | Cho biết nhật ký kế toán của bút toán. | Lấy từ trường journal_id. | Nhật ký (journal_id) | [Code] |
| Phân bổ phân tích | Analytic Distribution | `analytic_distribution` | Cho biết phân bổ cho các tài khoản phân tích. | Lấy từ trường analytic_distribution. | Phân bổ phân tích (analytic_distribution) | [Code] |
| Ngày | Date | `date` | Cho biết ngày của bút toán. | Lấy từ trường date. | Ngày (date) | [Code] |
| Ngày đến hạn | Due Date | `date_maturity` | Cho biết ngày đến hạn của bút toán. | Lấy giá trị nhỏ nhất của trường date_maturity. | Ngày đến hạn (date_maturity) | [Code] |
| Công ty | Company | `company_id` | Công ty chủ quản của bút toán. | Lấy từ trường company_id. | Công ty của bút toán (company_id) | [Code] |
| Tiền tệ công ty | Company Currency | `company_currency_id` | Loại tiền tệ của công ty. | Lấy từ trường company_currency_id. | Tiền tệ công ty (company_currency_id) | [Code] |
| Nợ | Debit | `debit` | Số tiền ghi nợ. | Tính dựa trên tổng số dư (balance) nhân với dấu của bút toán (storno_sign). Nếu là bút toán nhiều đối ứng (is_manyxmany = False) và có số dư dương, lấy giá trị tuyệt đối của số dư. | Số nợ (debit) | [Code] |
| Có | Credit | `credit` | Số tiền ghi có. | Tính dựa trên tổng số dư (balance) nhân với dấu của bút toán (storno_sign). Nếu là bút toán nhiều đối ứng (is_manyxmany = False) và có số dư âm, lấy giá trị tuyệt đối của số dư. | Số có (credit) | [Code] |
| Số dư | Balance | `balance` | Số dư của bút toán. | Tính bằng cách lấy tổng số dư của dòng bút toán nhân với dấu của dòng bút toán. Nếu là bút toán nhiều đối ứng, lấy giá trị tuyệt đối của số dư đối ứng lớn nhất. | Số dư của bút toán (balance) | [Code] |
| Số tiền còn lại | Amount Residual | `amount_residual` | Số tiền còn lại của bút toán. | Giá trị mặc định là 0. | Số tiền còn lại (amount_residual) | [Code] |
| Ngoại tệ | Amount Currency | `amount_currency` | Số tiền bằng ngoại tệ. | Tính bằng cách lấy tổng số dư của dòng bút toán nhân với dấu của dòng bút toán. Nếu là bút toán nhiều đối ứng, lấy giá trị tuyệt đối của số dư đối ứng lớn nhất. | Ngoại tệ (amount_currency) | [Code] |
| Tiền tệ | Currency | `currency_id` | Loại tiền tệ của bút toán. | Lấy từ trường Tiền tệ của dòng bút toán. | Tiền tệ (currency_id) | [Code] |
| Thanh toán | Payment | `payment_id` | Cho biết chứng từ thanh toán liên kết với bút toán. | Lấy từ trường payment_id của bút toán. | Chứng từ thanh toán (payment_id) | [Code] |
| Nhãn | Label | `name` | Cho biết tên của bút toán. | Lấy từ trường name của bút toán. | Tên của bút toán (name) | [Code] |
| Đối ứng thanh toán | Description Counterpart | `description_ctp` | Cho biết tên tài khoản đối ứng thanh toán. | [?] | Mô tả tài khoản đối ứng (description_ctp) | [Code] |
| Tham chiếu | Reference | `ref` | Cho biết thông tin tham chiếu của bút toán. | Lấy từ trường ref của bút toán. | Tham chiếu (ref) | [Code] |
| Số bút toán | Move Name | `move_name` | Số của bút toán. | Lấy từ trường move_name. | Số bút toán (move_name) | [Code] |
| Loại tài khoản | Account Type | `account_type` | Loại của tài khoản. | Lấy từ trường account_type. | Loại tài khoản (account_type) | [Code] |
| Hạng mục bút toán | Journal Items | `aml_ids` | Hạng mục của bút toán. | Lấy từ trường aml_ids. | Hạng mục bút toán (aml_ids) | [Code] |
| TK đối ứng | Counterpart Account | `ctp_account_id` | Tài khoản đối ứng của bút toán. | Lấy từ trường ctp_account_id khi am.is_manyxmany là False. | TK đối ứng (ctp_account_id) | [Code] |
| TK đối ứng | Counterpart Account Name | `ctp_account_name` | Tên tài khoản đối ứng của bút toán. | Lấy tên tài khoản từ bảng đối ứng khi trường is_manyxmany là False. | Tên tài khoản đối ứng (ctp_account_name) | [Code] |
| Đối tượng đối ứng | Counterpart Partner | `ctp_partner_id` | Đối tượng đối ứng của bút toán. | Lấy đối tượng từ bảng đối ứng khi trường is_manyxmany là False. | Đối tượng đối ứng (ctp_partner_id) | [Code] |
| Mã TK đối ứng | Counterpart Account Code | `ctp_account_code` | Mã tài khoản đối ứng của bút toán. | Lấy mã tài khoản từ bảng đối ứng khi trường is_manyxmany là False. | Mã tài khoản đối ứng (ctp_account_code) | [Code] |
| Mã tài khoản | Account Code | `account_code` | Mã tài khoản của dòng bút toán. | Lấy mã tài khoản từ bảng tài khoản. | Mã tài khoản (account_code) | [Code] |
| Ngày chứng từ | Document Date | `document_date` | Ngày của chứng từ hoặc ngày của bút toán. | Lấy giá trị lớn nhất của document_date nếu tồn tại, nếu không thì lấy giá trị lớn nhất của date. | Ngày chứng từ (document_date) | [Code] |
| Số đối soát | Matching Number | `full_reconcile_id` | Số định danh cho việc đối soát. | Lấy từ trường full_reconcile_id. | Số đối soát (full_reconcile_id) | [Code] |
| Là bên nợ | Is Debit | `is_debit` | Xác định bút toán thuộc bên nợ hay bên có. | Tính dựa trên tổng số dư (balance) nhân với dấu đảo ngược (storno_sign) và so sánh với giá trị tuyệt đối của số dư đối ứng. | Là bên nợ (is_debit) | [Code] |
| Số lượng còn lại | Balance Qty | `product_qty_balance` | Số lượng sản phẩm còn lại. | Tính tổng của trường product_qty_balance. | Số lượng còn lại (product_qty_balance) | [Code] |
| Số lượng bên nợ | Debit Qty | `product_qty_debit` | Số lượng sản phẩm ghi nhận bên nợ. | Tổng hợp từ trường product_qty_debit (account.move.line). | Số lượng bên nợ (product_qty_debit) | [Code] |
| Số lượng bên có | Credit Qty | `product_qty_credit` | Số lượng sản phẩm ghi nhận bên có. | Tổng hợp từ trường product_qty_credit (account.move.line). | Số lượng bên có (product_qty_credit) | [Code] |
| Số lượng | Qty | `quantity` | Số lượng sản phẩm. | Tổng hợp từ trường quantity (account.move.line). | Số lượng (quantity) | [Code] |
| Trạng thái | Status | `parent_state` | Trạng thái của chứng từ. | Lấy từ trường state (account.move). | Trạng thái (state) | [Code] |
| Loại | Type | `move_type` | Cho biết loại chứng từ. | Lấy từ trường move_type của chứng từ. | Loại chứng từ (move_type) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

Không có số dư đầu kỳ.

Không có số dư cuối kỳ.

## 9. Ví dụ
Số liệu minh họa. Điều kiện: Dòng bút toán đối ứng cho chứng từ kế toán. Tài khoản 1111.

| Ngày | Số hiệu | Diễn giải | TK đối ứng | PS Nợ | PS Có | Số dư Nợ | Số dư Có |
|---|---|---|---|---|---|---|---|
| - | - | Số dư đầu kỳ | - | - | - | 1.000.000.000 | - |
| 01/01 | INV-001 | Doanh thu bán hàng | 1311 | 1.000.000.000 | - | 2.000.000.000 | - |
| 01/01 | INV-001 | Doanh thu bán hàng | 1311 | 1.000.000.000 | - | 3.000.000.000 | - |
| 01/01 | INV-010 | - | - | 1.000.000.000 | - | 4.000.000.000 | - |
| Đa dạng | ABC-001 | Mua hàng hóa | 1311 | - | 1.000.000.000 | 3.000.000.000 | - |
| - | - | Cộng số phát sinh | - | 3.000.000.000 | 1.000.000.000 | - | - |
| - | - | Số dư cuối kỳ | - | - | - | 3.000.000.000 | - |

Kiểm tra: 1.000.000.000 + 3.000.000.000 - 1.000.000.000 = 3.000.000.000.

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Kế toán → Sổ nhật ký → xb_account.menu_action_move_line_views_form | Tính năng kỹ thuật |

## 12. Hỏi đáp
#### Cột Nợ lấy từ đâu?
Tính dựa trên tổng số dư (balance) nhân với dấu của bút toán (storno_sign). Nếu là bút toán nhiều đối ứng (is_manyxmany = False) và có số dư dương, lấy giá trị tuyệt đối của số dư. Nguồn: Số nợ (debit). Xem mục 7.

#### Cột Có lấy từ đâu?
Tính dựa trên tổng số dư (balance) nhân với dấu của bút toán (storno_sign). Nếu là bút toán nhiều đối ứng (is_manyxmany = False) và có số dư âm, lấy giá trị tuyệt đối của số dư. Nguồn: Số có (credit). Xem mục 7.

#### Cột Số dư lấy từ đâu?
Tính bằng cách lấy tổng số dư của dòng bút toán nhân với dấu của dòng bút toán. Nếu là bút toán nhiều đối ứng, lấy giá trị tuyệt đối của số dư đối ứng lớn nhất. Nguồn: Số dư của bút toán (balance). Xem mục 7.

#### Cột Số tiền còn lại lấy từ đâu?
Giá trị mặc định là 0. Nguồn: Số tiền còn lại. Xem mục 7.

#### Cột Ngoại tệ lấy từ đâu?
Tính bằng cách lấy tổng số dư của dòng bút toán nhân với dấu của dòng bút toán. Nếu là bút toán nhiều đối ứng, lấy giá trị tuyệt đối của số dư đối ứng lớn nhất. Nguồn: Ngoại tệ. Xem mục 7.

#### Vì sao báo cáo không có số dư đầu kỳ và cuối kỳ?
Hệ thống không thiết lập dòng số dư đầu kỳ và cuối kỳ cho báo cáo này.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
