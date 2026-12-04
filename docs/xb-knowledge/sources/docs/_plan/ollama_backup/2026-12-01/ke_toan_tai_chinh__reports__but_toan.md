---
title: Bút toán
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:action_print_journal_entries
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Bút toán

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Bút toán được sử dụng để theo dõi và quản lý các nghiệp vụ kế toán phát sinh trong hệ thống. Bộ phận kế toán sử dụng báo cáo này để kiểm tra chi tiết các bút toán, đối chiếu số liệu và quản lý dòng tiền. Dữ liệu báo cáo được lấy từ các chứng từ Bút toán.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: Excel (.xlsx). Chọn nhiều chứng từ thì gộp vào một file, mỗi chứng từ một dòng/khối. Bố cục lấy từ file mẫu journal_entries_template.ods (mẫu cố định, sửa mẫu là đổi báo cáo). [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được trích xuất từ dữ liệu của loại chứng từ Bút toán.

*   Dữ liệu được lấy từ model Bút toán.
*   Hệ thống thực hiện vòng lặp để sinh dòng cho báo cáo dựa trên các dòng liên quan của mỗi Bút toán được chọn.
*   Các dòng con được lọc dựa trên điều kiện chưa xác định [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Bút toán được trình bày với cấu trúc gồm 3 phần chính:

Phần đầu
Phần này bao gồm tiêu đề báo cáo và các hàng tiêu đề cột. Các cột được nhóm và hiển thị theo cấu trúc mẫu định sẵn.

Phần thân
Phần này chứa dữ liệu chi tiết của các bút toán. Hệ thống hiển thị 22 cột dữ liệu bao gồm:
*   Nhóm thông tin chung: Tên hiển thị, IPC, Tham chiếu, Ngày hoạch toán, Analytic Distribution, Sổ nhật ký, Tự động vào sổ, Cần kiểm tra, Vị trí tài chính, Is Initial Balance.
*   Nhóm chi tiết dòng: Đối tác, Sản phẩm, Tài khoản, Tài khoản đối chiếu, Nhãn, Phân bổ phân tích, Nợ, Có, Tiền tệ, Thuế, Ngày chiết khấu, Số tiền chiết khấu theo loại tiền tệ.

Các dòng dữ liệu được sắp xếp theo thứ tự chứng từ được chọn.

Phần cuối
Báo cáo không bao gồm dòng tổng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tên hiển thị | - | `doc.display_name or ''` | Cho biết tên hiển thị của bút toán. | Lấy từ trường display_name của bút toán. | Tên hiển thị (account.move.display_name) | [Code] |
| IPC | - | `doc.custom_construction_ipc_id.display_name or ''` | Cho biết mã IPC của bút toán. | Lấy từ trường custom_construction_ipc_id.display_name của bút toán. | IPC (account.move.custom_construction_ipc_id.display_name) | [Code] |
| Tham chiếu | - | `doc.ref or ''` | Cho biết tham chiếu của bút toán. | Lấy từ trường ref của bút toán. | Tham chiếu (account.move.ref) | [Code] |
| Ngày hoạch toán | - | `doc.post_date.strftime('%d/%m/%Y') if doc.post_date else ''` | Cho biết ngày hoạch toán của bút toán. | Lấy từ trường post_date của bút toán và định dạng thành dd/mm/yyyy. | Ngày hoạch toán (account.move.post_date) | [Code] |
| Analytic Distribution | - | `doc.display_analytic_distribution_for_report()` | Phân bổ phân tích cho báo cáo | Lấy giá trị từ hàm hiển thị phân bổ phân tích cho báo cáo của chứng từ. | Phân bổ phân tích cho báo cáo (display_analytic_participation_for_report) | [?] |
| Sổ nhật ký | - | `doc.journal_id.name or ''` | [?] | [?] | [?] | [?] |
| Tự động vào sổ | - | `doc.auto_post and dict(doc._fields['auto_post']._description_selection(doc.env)).get(doc.auto_post) or ''` | Trạng thái tự động ghi sổ của bút toán | Lấy giá trị từ trường Tự động ghi sổ của đối tượng bút toán. Nếu không có giá trị, hiển thị trống. | Trạng thái Tự động ghi sổ (auto_post) | [Code] |
| Cần kiểm tra | - | `'Yes' if doc.to_check else 'No'` | [?] | [?] | [?] | [?] |
| Vị trí tài chính | - | `doc.fiscal_position_id.display_name or ''` | [?] | [?] | [?] | [?] |
| Is Initial Balance | - | `'Yes' if doc.is_initial_balance else 'No'` | [?] | [?] | [?] | [?] |
| Đối tác | - | `line.partner_id.name or ''` | [?] | [?] | [?] | [?] |
| Sản phẩm | - | `line.product_id.name or ''` | [?] | [?] | [?] | [?] |
| Tài khoản | - | `line.account_id.display_name or ''` | Cho biết tài khoản kế toán sử dụng cho dòng bút toán. | Lấy tên hiển thị của tài khoản. | Tên hiển thị của tài khoản (line.account_id.display_name) | [Code] |
| Tài khoản đối chiếu | - | `'Yes' if line.is_account_reconcile else 'No'` | Cho biết dòng bút toán có phải là tài khoản đối chiếu hay không. | Kiểm tra điều kiện nếu dòng bút toán là tài khoản đối chiếu thì trả về Yes, ngược lại trả về No. | Trạng thái tài khoản đối chiếu (line.is_account_reconcile) | [Code] |
| Nhãn | - | `line.name or ''` | Cho biết nhãn của dòng bút toán. | Lấy tên của dòng bút toán. | Nhãn của dòng bút toán (line.name) | [Code] |
| Phân bổ phân tích | - | `line.display_analytic_distribution_for_report()` | Cho biết phân bổ phân tích của dòng bút toán. | Gọi hàm hiển thị phân bổ phân tích cho báo cáo. | Phân bổ phân tích của dòng bút toán (line.display__analytic_distribution_for_report()) | [Code] |
| Nợ | - | `line.debit or 0` | [?] | [?] | [?] | [?] |
| Có | - | `line.credit or 0` | Số dư tín dụng của bút toán | Lấy giá trị từ trường Tín dụng của dòng bút toán. | Số dư tín dụng (line.credit) | [Code] |
| Tiền tệ | - | `line.currency_id.name or ''` | [?] | [?] | [?] | [?] |
| Thuế | - | `' | '.join(line.tax_ids.mapped('name'))` | [?] | [?] | [?] | [?] |
| Ngày chiết khấu | - | `line.discount_date.strftime('%d/%m/%Y') if line.discount_date else ''` | Cho biết ngày thực hiện chiết khấu. | Lấy từ trường ngày chiết khấu và định dạng thành dd/mm/yyyy nếu có. | Ngày chiết khấu (line.discount_date) | [Code] |
| Số tiền chiết khấu theo loại tiền tệ | - | `line.discount_amount_currency or 0` | Cho biết số tiền chiết khấu quy đổi theo loại tiền tệ. | Lấy từ trường số tiền chiết khấu theo loại tiền tệ hoặc mặc định là 0. | Số tiền chiết khấu theo loại tiền tệ (line.discount_amount_currency) | [Code] |
| Tên hiển thị | - | `doc.display_name or ''` | Cho biết tên hiển thị của bút toán. | Lấy từ trường tên hiển thị của bút toán. | Tên hiển thị (doc.display_name) | [Code] |
| IPC | - | `doc.custom_construction_ipc_id.display_name or ''` | Cho biết mã IPC. | Lấy từ trường mã IPC. | IPC (doc.custom_construction_ipc_id.display_name) | [Code] |
| Tham chiếu | - | `doc.ref or ''` | Cho biết mã tham chiếu của bút toán. | Lấy giá trị từ trường Tham chiếu (ref). | Tham chiếu của bút toán (ref) | [Code] |
| Ngày hoạch toán | - | `doc.post_date.strftime('%d/%m/%Y') if doc.post_date else ''` | [?] | [?] | [?] | [?] |
| Analytic Distribution | - | `doc.display_analytic_distribution_for_report()` | [?] | [?] | [?] | [?] |
| Sổ nhật ký | - | `doc.journal_id.name or ''` | [?] | [?] | [?] | [?] |
| Tự động vào sổ | - | `doc.auto_post and dict(doc._fields['auto_post']._description_selection(doc.env)).get(doc.auto_post) or ''` | Cho biết trạng thái tự động vào sổ của bút toán. | Lấy giá trị từ trường auto_post và hiển thị mô tả của lựa chọn. | Trạng thái tự động vào sổ (auto_post) | [Code] |
| Cần kiểm tra | - | `'Yes' if doc.to_check else 'No'` | Cho biết bút toán có cần kiểm tra hay không. | Kiểm tra điều kiện to_check; nếu đúng trả về Yes, nếu sai trả về No. | Cần kiểm tra (to_check) | [Code] |
| Vị trí tài chính | - | `doc.fiscal_position_id.display_name or ''` | Cho biết vị trí tài chính của bút toán. | Lấy tên hiển thị của trường fiscal_position_id. | Vị trí tài chính (fiscal_position_id) | [Code] |
| Is Initial Balance | - | `'Yes' if doc.is_initial_balance else 'No'` | Cho biết bút toán có phải là số dư đầu kỳ không. | Kiểm tra điều kiện is_initial_balance; nếu đúng trả về Yes, lặp lại cho No. | Số dư đầu kỳ (is_initial_balance) | [Code] |
| Đối tác | - | `line.partner_id.name or ''` | [?] | [?] | [?] | [?] |
| Sản phẩm | - | `line.product_id.name or ''` | [?] | [?] | [?] | [?] |
| Tài khoản | - | `line.account_id.display_name or ''` | Tên tài khoản kế toán được sử dụng trong bút toán. | Lấy từ tên hiển thị của tài khoản kế toán. | Tên hiển thị của tài khoản kế toán (Tài khoản) | [Code] |
| Tài khoản đối chiếu | - | `'Yes' if line.is_account_reconcile else 'No'` | [?] | [?] | [?] | [?] |
| Nhãn | - | `line.name or ''` | Cho biết tên của dòng bút toán. | Lấy từ trường name của dòng bút toán. | Tên của dòng bút toán (line.name) | [Code] |
| Phân bổ phân tích | - | `line.display_analytic_distribution_for_report()` | Cho biết sự phân bổ phân tích của dòng bút toán. | Gọi hàm display_analytic_distribution_for_report() trên dòng bút toán. | Phân bổ phân tích của dòng bút toán (line.display_analytic_distribution_for_report()) | [Code] |
| Nợ | - | `line.debit or 0` | Cho biết số tiền nợ của dòng bút toán. | Lấy từ trường debit của dòng bút toán, nếu không có giá trị thì lấy 0. | Số nợ của dòng bút toán (line.debit) | [Code] |
| Có | - | `line.credit or 0` | Cho biết số tiền có của dòng bút toán. | Lấy từ trường credit của dòng bút toán, nếu không có giá trị thì lấy 0. | Số có của dòng bút toán (line.credit) | [Code] |
| Tiền tệ | - | `line.currency_id.name or ''` | Cho biết loại tiền tệ của dòng bút toán. | Lấy tên của loại tiền tệ từ trường currency_id. | Loại tiền tệ của dòng bút toán (line.currency_id.name) | [Code] |
| Thuế | - | `' | '.join(line.tax_ids.mapped('name'))` | Cho biết các loại thuế áp dụng cho dòng bút toán. | Gộp các tên của các loại thuế từ trường tax_ids. | Các loại thuế của dòng bút toán (line.tax_ids.mapped('name')) | [Code] |
| Ngày chiết khấu | - | `line.discount_date.strftime('%d/%m/%Y') if line.discount_date else ''` | Cho biết ngày thực hiện chiết khấu. | Lấy ngày từ trường discount_date nếu có, nếu không thì để trống. | Ngày chiết khấu của dòng bút toán (line.discount__date) | [Code] |
| Số tiền chiết khấu theo loại tiền tệ | - | `line.discount_amount_currency or 0` | Cho biết số tiền chiết khấu quy đổi theo loại tiền tệ. | Lấy giá trị từ trường discount_amount_currency nếu có, nếu không thì lấy giá trị 0. | Số tiền chiết khấu của dòng bút toán (line.discount_amount_currency) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Bút toán hiển thị thông tin chi tiết về các bút toán trong hệ thống, bao gồm thông tin chung của bút toán và các dòng chi tiết phát sinh.

#### Cấu trúc báo cáo
Báo cáo bao gồm các thông tin sau:



#### Ví dụ số liệu minh họa
Ví dụ về dữ liệu báo cáo với các giá trị giả định:

| Tên hiển thị | IPC | Tham chiếu | Ngày hoạch toán | Tự động vào sổ | Tài khoản | Nhãn | Có |
|---|---|---|---|---|---|---|---|
| Bút toán 001 | IPC01 | REF001 | 01/01/2024 | Yes | Tài khoản 101 | Nhãn A | 1000 |
| Bút toán 002 | IPC02 | REF002 | 02/01/2024 | No | Tài khoản 102 | Nhãn B | 2000 |

Kiểm tra phép tính: 1000 + 2000 = 3000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Tên hiển thị lấy từ đâu?
Lấy từ trường display_name của bút toán. Nguồn: Tên hiển thị. Xem mục 7.

#### Cột IPC lấy từ đâu?
Lấy từ trường custom_construction_ipc_id.display_name của bút toán. Nguồn: IPC. Xem mục 7.

#### Cột Tham chiếu lấy từ đâu?
Lấy từ trường ref của bút toán. Nguồn: Tham chiếu. Xem mục 7.

#### Cột Ngày hoạch toán lấy từ đâu?
Lấy từ trường post_date của bút toán và định dạng thành dd/mm/yyyy. Nguồn: Ngày hoạch toán. Xem mục 7.

#### Cột Analytic Distribution lấy từ đâu?
Lấy giá trị từ hàm hiển thị phân bổ phân tích cho báo cáo của chứng từ. Nguồn: Phân bổ phân tích cho báo cáo. Xem mục 7.

#### Vì sao báo cáo không hiển thị dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo hiển thị các chứng từ khác với bộ lọc?
Báo cáo in theo chứng từ đang chọn khi không có bộ lọc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
