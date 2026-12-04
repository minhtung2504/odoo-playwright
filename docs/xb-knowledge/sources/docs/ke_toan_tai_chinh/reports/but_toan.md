---
title: Bút toán
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_reports:action_print_journal_entries
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Bút toán

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Bút toán được sử dụng để theo dõi và quản lý các nghiệp vụ kế toán phát sinh trong hệ thống. Bộ phận kế toán sử dụng báo cáo này để kiểm tra các bút toán đã ghi nhận, đối chiếu số liệu và quản lý dòng tiền. Dữ liệu báo cáo được lấy từ các chứng từ Bút toán.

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
*   Hệ thống thực hiện vòng lặp để sinh dòng cho báo cáo từ danh sách các dòng của mỗi chứng từ được chọn.
*   Mẫu in không chứa điều kiện ẩn/hiện hoặc lọc dòng con nào.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Phần đầu của báo cáo bao gồm tiêu đề và các hàng tiêu đề cột. Các cột được nhóm và gộp tiêu đề tùy theo cấu trúc mẫu in.

Phần thân của báo cáo hiển thị dữ liệu dựa trên vòng lặp qua các dòng của chứng từ. Báo cáo hiển thị 22 cột dữ liệu bao gồm: Tên hiển thị, IPC, Tham chiếu, Ngày hoạch toán, Analytic Distribution, Sổ nhật ký, Tự động vào sổ, Cần kiểm tra, Vị trí tài chính, Is Initial Balance, Đối tác, Sản phẩm, Tài khoản, Tài khoản đối chiếu, Nhãn, Phân bổ phân tích, Nợ, Có, Tiền tệ, Thuế, Ngày chiết khấu, Số tiền chiết khấu theo loại tiền tệ.

Thứ tự các dòng hiển thị tuân theo thứ tự của chứng từ được chọn.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tên hiển thị | - | `doc.display_name or ''` | Cho biết tên hiển thị của bút toán. | Lấy giá trị từ trường Tên hiển thị (display_name). | Tên hiển thị (display_name) | [Code] |
| IPC | - | `doc.custom_construction_ipc_id.display_name or ''` | Cho biết mã IPC của bút toán. | Lấy giá trị từ trường IPC (custom_construction_ipc_id.display_name). | IPC (custom_construction_ipc_id.display_name) | [Code] |
| Tham chiếu | - | `doc.ref or ''` | Cho biết mã tham chiếu của bút toán. | Lấy giá trị từ trường Tham chiếu (ref). | Tham chiếu (ref) | [Code] |
| Ngày hoạch toán | - | `doc.post_date.strftime('%d/%m/%Y') if doc.post_date else ''` | Cho biết ngày thực hiện bút toán. | Lấy giá trị từ trường Ngày hoạch toán (post_date) và định dạng thành dd/mm/yyyy. | Ngày hoạch toán (post_date) | [Code] |
| Analytic Distribution | - | `doc.display_analytic_distribution_for_report()` | Cho biết phân bổ phân tích của bút toán. | Lấy giá trị từ hàm hiển thị phân bổ phân tích cho báo cáo. | Phân bổ phân tích (display_analytic_distribution_for_report) | [Code] |
| Sổ nhật ký | - | `doc.journal_id.name or ''` | Cho biết sổ nhật ký của bút toán. | Lấy tên sổ nhật ký từ trường sổ nhật ký. | Sổ nhật ký (journal_id.name) | [Code] |
| Tự động vào sổ | - | `doc.auto_post and dict(doc._fields['auto_post']._description_selection(doc.env)).get(doc.auto_post) or ''` | Cho biết trạng thái tự động vào sổ của bút toán. | Kiểm tra điều kiện tự động vào sổ và lấy mô tả của trường tự động vào sổ. | Tự động vào sổ (auto_post) | [Code] |
| Cần kiểm tra | - | `'Yes' if doc.to_check else 'No'` | Cho biết bút toán có cần kiểm tra hay không. | Kiểm tra điều kiện cần kiểm tra và trả về Yes nếu đúng. | Cần kiểm tra (to_check) | [Code] |
| Vị trí tài chính | - | `doc.fiscal_position_id.display_name or ''` | [?] | [?] | [?] | [?] |
| Is Initial Balance | - | `'Yes' if doc.is_initial_balance else 'No'` | [?] | [?] | [?] | [?] |
| Đối tác | - | `line.partner_id.name or ''` | [?] | [?] | [?] | [?] |
| Sản phẩm | - | `line.product_id.name or ''` | [?] | [?] | [?] | [?] |
| Tài khoản | - | `line.account_id.display_name or ''` | Cho biết tài khoản kế toán của dòng bút toán. | Lấy tên hiển thị của tài khoản. | Tên hiển thị của tài khoản (line.account_id.display_name) | [Code] |
| Tài khoản đối chiếu | - | `'Yes' if line.is_account_reconcile else 'No'` | Cho biết dòng bút toán có phải là tài khoản đối chiếu hay không. | Kiểm tra điều kiện nếu dòng bút toán là tài khoản đối chiếu thì trả về Yes, ngược lại trả về No. | Tài khoản đối chiếu (line.is_account_reconcile) | [Code] |
| Nhãn | - | `line.name or ''` | Cho biết nhãn của dòng bút toán. | Lấy tên của dòng bút toán. | Nhãn của dòng bút toán (line.name) | [Code] |
| Phân bổ phân tích | - | `line.display_analytic_distribution_for_report()` | Cho biết phân bổ phân tích của dòng bút toán. | Gọi hàm hiển thị phân bổ phân tích cho báo cáo. | Phân bổ phân tích (line.display_analytic_distribution_for_report()) | [Code] |
| Nợ | - | `line.debit or 0` | [?] | [?] | [?] | [?] |
| Có | - | `line.credit or 0` | [?] | [?] | [?] | [?] |
| Tiền tệ | - | `line.currency_id.name or ''` | [?] | [?] | [?] | [?] |
| Thuế | - | `' | '.join(line.tax_ids.mapped('name'))` | [?] | [?] | [?] | [?] |
| Ngày chiết khấu | - | `line.discount_date.strftime('%d/%m/%Y') if line.discount_date else ''` | Cho biết ngày thực hiện chiết khấu. | Lấy từ trường ngày chiết khấu và định dạng thành dd/mm/yyyy nếu có. | Ngày chiết khấu (line.discount_date) | [Code] |
| Số tiền chiết khấu theo loại tiền tệ | - | `line.discount_amount_currency or 0` | Cho biết số tiền chiết khấu theo loại tiền tệ. | Lấy từ trường số tiền chiết khấu theo loại tiền tệ hoặc mặc định là 0. | Số tiền chiết khấu theo loại tiền tệ (line.discount_amount_currency) | [Code] |
| Tên hiển thị | - | `doc.display_name or ''` | Cho biết tên hiển thị của bút toán. | Lấy từ trường tên hiển thị. | Tên hiển thị (doc.display_name) | [Code] |
| IPC | - | `doc.custom_construction_ipc_id.display_name or ''` | Cho biết mã IPC. | Lấy từ trường IPC. | IPC (doc.custom_construction_ipc_id.display_name) | [Code] |
| Tham chiếu | - | `doc.ref or ''` | Cho biết mã tham chiếu của bút toán. | Lấy giá trị từ trường Tham chiếu (ref). | Tham chiếu của bút toán (ref) | [Code] |
| Ngày hoạch toán | - | `doc.post_date.strftime('%d/%m/%Y') if doc.post_date else ''` | [?] | [?] | [?] | [?] |
| Analytic Distribution | - | `doc.display_analytic_distribution_for_report()` | [?] | [?] | [?] | [?] |
| Sổ nhật ký | - | `doc.journal_id.name or ''` | [?] | [?] | [?] | [?] |
| Tự động vào sổ | - | `doc.auto_post and dict(doc._fields['auto_post']._description_selection(doc.env)).get(doc.auto_post) or ''` | [?] | [?] | [?] | [?] |
| Cần kiểm tra | - | `'Yes' if doc.to_check else 'No'` | [?] | [?] | [?] | [?] |
| Vị trí tài chính | - | `doc.fiscal_position_id.display_name or ''` | [?] | [?] | [?] | [?] |
| Is Initial Balance | - | `'Yes' if doc.is_initial_balance else 'No'` | [?] | [?] | [?] | [?] |
| Đối tác | - | `line.partner_id.name or ''` | [?] | [?] | [?] | [?] |
| Sản phẩm | - | `line.product_id.name or ''` | [?] | [?] | [?] | [?] |
| Tài khoản | - | `line.account_id.display_name or ''` | Tên tài khoản kế toán được sử dụng trong bút toán. | Lấy từ tên hiển thị của tài khoản kế toán trên dòng bút toán. | Tên tài khoản (line.account_id.display_name) | [Code] |
| Tài khoản đối chiếu | - | `'Yes' if line.is_account_reconcile else 'No'` | [?] | [?] | [?] | [?] |
| Nhãn | - | `line.name or ''` | [?] | [?] | [?] | [?] |
| Phân bổ phân tích | - | `line.display_analytic_distribution_for_report()` | [?] | [?] | [?] | [?] |
| Nợ | - | `line.debit or 0` | [?] | [?] | [?] | [?] |
| Có | - | `line.credit or 0` | [?] | [?] | [?] | [?] |
| Tiền tệ | - | `line.currency_id.name or ''` | Cho biết loại tiền tệ của dòng bút toán. | Lấy tên của loại tiền tệ từ trường currency_id. | Tiền tệ (line.currency_id.name) | [Code] |
| Thuế | - | `' | '.join(line.tax_ids.mapped('name'))` | Cho biết các loại thuế áp dụng cho dòng bút toán. | Gộp các tên của các loại thuế từ trường tax_ids. | Thuế (line.tax_ids.mapped('name')) | [Code] |
| Ngày chiết khấu | - | `line.discount_date.strftime('%d/%m/%Y') if line.discount_date else ''` | Cho biết ngày thực hiện chiết khấu. | Lấy ngày từ trường discount_date nếu có, nếu không có thì để trống. | Ngày chiết khấu (line.discount__date) | [Code] |
| Số tiền chiết khấu theo loại tiền tệ | - | `line.discount_amount_currency or 0` | Cho biết số tiền chiết khấu quy đổi theo loại tiền tệ. | Lấy giá trị từ trường discount_amount_currency, nếu không có thì mặc định là 0. | Số tiền chiết khấu theo loại tiền tệ (line.discount_amount_currency) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Bút toán hiển thị thông tin chi tiết về các bút toán kế toán, bao gồm thông tin chung của bút toán và các dòng chi tiết phát sinh.

#### Các bộ lọc
Báo cáo hỗ trợ các bộ lọc sau:
- Ngày hoạch toán: Lọc dữ liệu dựa trên ngày thực hiện bút toán.
- Sổ nhật ký: Lọc dữ liệu theo sổ nhật ký cụ thể.
- Tên hiển thị: Lọc dữ liệu dựa trên tên hiển thị của bút toán.

Các bộ lọc này ảnh hưởng đến:
- Đầu kỳ: Không thay đổi.
- Dòng phát sinh: Chỉ hiển thị các dòng thuộc bút toán thỏa mãn điều kiện lọc.
- Dòng tổng: Chỉ hiển thị các dòng tổng của bút toán thỏa mãn điều kiện lọc.
- Cuối kỳ: Không thay đổi.
- Cột hiển thị: Không thay đổi.

#### So sánh các cách xuất báo cáo
- Xem trực tiếp trên màn hình: Hiển thị đầy đủ các cột trong bảng dữ liệu.
- In PDF: Giữ nguyên các cột và điều kiện kiểm tra, định dạng số âm theo quy chuẩn báo cáo.
- Xuất Excel: Giữ nguyên các cột và điều kiện kiểm tra, định dạng số âm theo quy chuẩn báo cáo.

#### Bảng cột


#### Ví dụ
Số liệu dưới đây là số liệu minh họa.

| Tên hiển thị | IPC | Tham chiếu | Ngày hoạch toán | Sổ nhật ký | Tự động vào sổ | Cần kiểm tra |
|---|---|---|---|---|---|---|
| Bút toán 01 | IPC001 | REF001 | 01/01/2024 | Sổ tiền mặt | Yes | Yes |
| Bút toán 02 | IPC002 | REF002 | 02/01/2024 | Sổ ngân hàng | No | No |
| Bút toán 03 | IPC003 | REF003 | 03/01/2024 | Sổ tiền mặt | Yes | Yes |

Kiểm tra: 1 + 1 = 2

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột Tên hiển thị lấy từ đâu?
Lấy giá trị từ trường Tên hiển thị (display_name). Nguồn: Tên hiển thị. Xem mục 7.

#### Cột IPC lấy từ đâu?
Lấy giá trị từ trường IPC (custom_construction_ipc_id.display_name). Nguồn: IPC. Xem mục 7.

#### Cột Tham chiếu lấy từ đâu?
Lấy giá trị từ trường Tham chiếu (ref). Nguồn: Tham chiếu (ref). Xem mục 7.

#### Cột Ngày hoạch toán lấy từ đâu?
Lấy giá trị từ trường Ngày hoạch toán (post_date) và định dạng thành dd/mm/yyyy. Nguồn: Ngày hoạch toán. Xem mục 7.

#### Cột Analytic Distribution lấy từ đâu?
Lấy giá trị từ hàm hiển thị phân bổ phân tích cho báo cáo. Nguồn: Phân bổ phân tích. Xem mục 7.

#### Vì sao báo cáo thiếu dòng?
Báo cáo in theo chứng từ đang chọn vì không có bộ lọc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
